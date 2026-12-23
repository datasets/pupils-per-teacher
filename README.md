South Korea had 57 primary school pupils for every teacher in 1971. In 2024 it had 14.5, well under the world average of 23. This dataset gives the number of pupils per teacher in primary and secondary schools, year by year since 1970, for over 200 countries and territories.

## What stands out

- **The world has improved slowly.** There were 28 primary pupils for every teacher in 1970 and 23 in 2024.
- **The countries that are poorest today are no better off than in 1970.** They had 36 primary pupils per teacher then, 44 in 2003 and 40 in 2024. Today's high-income countries went from 20 to 14.
- **China and India have fallen a long way too.** China went from 29 primary pupils per teacher in 1970 to 16 in 2024. India went from about 41 in 2003 to 28 in 2024.
- **The highest figures are mostly in Africa.** Chad had 56 in 2024, Malawi 54 and Tanzania 50. Norway had 8.

## Data

`data/pupils-per-teacher.csv` has one row per country and year, with `primary` and `secondary` pupils per teacher.

`area_type` is `country` or `group`. The groups are the world and the World Bank's four income groups. Each group is the countries on the Bank's July 2026 list, in every year. `estimated` says which figures are estimates by UNESCO or by the country itself.

## Caveats

- **This is not class size.** It divides all pupils by all teachers, and teachers do not teach every hour. Classes are usually bigger than these numbers.
- **It counts heads.** A part-time teacher counts as one.
- **Years are school years by the year they end,** so 2024 is mostly the 2023-24 school year.
- **There are many gaps.** Few countries have a figure for every year, and the figures for 2025 and 2026 cover only some countries. Compare countries in 2024 or 2023.
- **Some jumps are changes in counting.** The United Kingdom's figures jump between 2014 and 2017, from 17 to 23 in primary and from 16 to 32 in secondary. Pakistan's primary figure goes from 48 in 2023 to 57 in 2024, when the number of teachers counted fell by an eighth. India's falls from 28 in 2024 to 24 in 2025, with 12 million fewer pupils counted. Mali's goes from 40 in 2021 to 112 in 2023, and is probably a mistake.
- We left out two figures that cannot be right: Micronesia in 2013 and 2014, given as 438 and 377 primary pupils per teacher. We also left out nursery schools, where the figures jump about too much to trust.

## Source and licence

UNESCO Institute for Statistics (UIS), [databrowser.uis.unesco.org](https://databrowser.uis.unesco.org/), extracted 23 December 2026, licensed under [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/). If you share a changed version, use the same licence. We shortened some country names and rounded to one decimal place.

## Upkeep

Updated quarterly if UNESCO has released new data, which it does two or three times a year. A GitHub Actions job looks every month, runs `python3 scripts/build.py` and a data check, and commits if the figures changed. The figures above are from the November 2026 release.
