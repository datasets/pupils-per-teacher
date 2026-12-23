South Korea had 57 primary school pupils for every teacher in 1971. In 2024 it had 14.5. Pakistan has gone the other way, from 41 to 58. This dataset gives the number of pupils per teacher in primary and secondary schools, year by year since 1970, for over 200 countries and territories.

## What stands out

- **The world has improved slowly.** There were 28 primary pupils for every teacher in 1970 and 23 in 2024.
- **The poorest countries have not improved at all.** Low-income countries had 36 primary pupils per teacher in 1970 and 40 in 2024. High-income countries went from 20 to 14.
- **China did it early.** It had 29 primary pupils per teacher in 1970 and 16 now. India is at 24, from about 40 as late as 2003.
- **Pakistan has the most of any country with a 2024 figure,** at 57, just ahead of South Sudan and Chad.

## Data

`data/pupils-per-teacher.csv` has one row per country and year, with `primary` and `secondary` pupils per teacher.

`area_type` is `country` or `group`. The groups are the world and the World Bank's four income groups. `estimated` says which figures are estimates by UNESCO or by the country itself.

## Caveats

- **This is not class size.** It divides all pupils by all teachers, and teachers do not teach every hour. Classes are usually bigger than these numbers.
- **It counts heads.** A part-time teacher counts as one.
- **There are many gaps.** Few countries have a figure for every year, and the figures for 2025 and 2026 cover only some countries. Compare countries in 2024 or 2023.
- **Some jumps are changes in counting.** The United Kingdom's secondary figure goes from about 16 to 32 between 2015 and 2017. Mali's primary figure goes from 40 in 2021 to 112 in 2023, and may be a mistake.
- We left out two figures that cannot be right: Micronesia in 2013 and 2014, given as 438 and 377 primary pupils per teacher. We also left out nursery schools, where the figures jump about too much to trust.

## Source and licence

UNESCO Institute for Statistics (UIS), [databrowser.uis.unesco.org](https://databrowser.uis.unesco.org/), extracted 23 December 2026, licensed under [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/). If you share a changed version, use the same licence. We shortened some country names and rounded to one decimal place.

## Upkeep

Updated quarterly, when UNESCO releases new education data. A GitHub Actions job looks every month, runs `python3 scripts/build.py` and a data check, and commits if the figures changed. The figures above are from the November 2026 release.
