#!/usr/bin/env python3
"""Build data/pupils-per-teacher.csv from the UNESCO Institute for Statistics' public API (CC BY-SA 4.0).

Pupil-teacher ratios, by headcount, for primary and secondary schools. Countries, plus the world and the
World Bank's income groups. Standard library plus curl.
"""
import csv, json, subprocess, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = 'https://api.uis.unesco.org/api/public/'
UA = 'DataHub (datahub.io)'
LEVELS = {'PTRHC.1': 'primary', 'PTRHC.2T3': 'secondary'}
GROUPS = {'UIS: World': 'World', 'WB: Low income': 'Low-income countries', 'WB: Lower middle income': 'Lower-middle-income countries',
          'WB: Upper middle income': 'Upper-middle-income countries', 'WB: High income': 'High-income countries'}
MOST = 150      # more pupils per teacher than this is taken as a mistake and left out: Micronesia in 2013 (438) and 2014 (377)
NAMES = {
    'Falkland Islands (Malvinas)': 'Falkland Islands', 'Sint Maarten (Dutch part)': 'Sint Maarten', 'Sudan (pre-secession)': 'Sudan before 2011',
    'Bolivia (Plurinational State of)': 'Bolivia', 'China, Hong Kong Special Administrative Region': 'Hong Kong',
    'China, Macao Special Administrative Region': 'Macao', "Democratic People's Republic of Korea": 'North Korea',
    'Republic of Korea': 'South Korea', 'Iran (Islamic Republic of)': 'Iran', "Lao People's Democratic Republic": 'Laos',
    'Micronesia (Federated States of)': 'Micronesia', 'the Republic of Naoero': 'Nauru', 'Netherlands (Kingdom of the)': 'Netherlands',
    'Republic of Moldova': 'Moldova', 'Russian Federation': 'Russia', 'Syrian Arab Republic': 'Syria', 'Türkiye': 'Turkey',
    'United Kingdom of Great Britain and Northern Ireland': 'United Kingdom', 'United Republic of Tanzania': 'Tanzania',
    'United States of America': 'United States', 'Venezuela (Bolivarian Republic of)': 'Venezuela', 'Viet Nam': 'Vietnam',
    "Côte d'Ivoire": "Cote d'Ivoire", 'Congo': 'Congo (Brazzaville)', 'Curaçao': 'Curacao', 'Réunion': 'Reunion', 'Åland Islands': 'Aland Islands',
}


def get(path):
    for n in range(4):
        r = subprocess.run(['curl', '-sSfg', '-m', '180', '-A', UA, API + path], capture_output=True)
        if r.returncode == 0:
            return json.loads(r.stdout)
        time.sleep(10 * (n + 1))
    raise SystemExit(f'{path}: {r.stderr.decode()}')


def main():
    names = {g['id']: g['name'] for g in get('definitions/geounits') if g['type'] == 'NATIONAL'}
    rows, est = {}, {}
    for code, level in LEVELS.items():
        for kind in ('NATIONAL', 'REGIONAL'):
            for r in get(f'data/indicators?indicator={code}&geoUnitType={kind}')['records']:
                g, year, v = r['geoUnit'].split(' (')[0], r['year'], r['value']      # income groups end in e.g. "(July 2026)"
                if kind == 'REGIONAL' and g not in GROUPS:
                    continue
                if v is None or r['magnitude']:      # magnitude NA: not applicable
                    continue
                if not 0.5 < v < MOST:
                    print('left out:', r)
                    continue
                assert r['qualifier'] in (None, 'UIS_EST', 'NAT_EST'), r
                k = (year, GROUPS[g] if g in GROUPS else NAMES.get(names[g], names[g]), '' if g in GROUPS else g, 'group' if g in GROUPS else 'country')
                rows.setdefault(k, {})[level] = f'{v:.1f}'
                if r['qualifier']:
                    est.setdefault(k, []).append(level)
    assert len({(k[0], k[1]) for k in rows}) == len(rows), 'duplicate names'
    with open(ROOT / 'data/pupils-per-teacher.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['year', 'area', 'country_code', 'area_type', *LEVELS.values(), 'estimated'])
        for k in sorted(rows, key=lambda k: (k[3], k[1], k[0])):
            w.writerow([*k, *(rows[k].get(x, '') for x in LEVELS.values()), ' and '.join(est.get(k, []))])
    print(len(rows), 'rows,', len({k[1] for k in rows if k[3] == 'country'}), 'countries, latest', max(k[0] for k in rows))


main()
