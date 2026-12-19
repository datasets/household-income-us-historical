In 2025 a US household needed about $354,000 to be in the top 5%; since 1967 that threshold has risen 137% in real terms, while the bottom fifth's has risen 52%. Annual US household income thresholds from 1967 to 2025, expressed throughout in **2025 dollars**. The series gives the upper income limit for each of the bottom four fifths of households and the lower limit for the top 5%, from the US Census Bureau's Current Population Survey.

## What stands out

In 2025, a household needed about **$354,000** in annual money income to enter the top 5%. The upper limit for the bottom fifth was about **$36,000**. These are household income thresholds, not individual earnings, group averages or wealth.

## Data

[Download the income CSV](https://datahub.io/core/household-income-us-historical/_r/-/data/household-income-us-historical.csv) · [Download source year labels](https://datahub.io/core/household-income-us-historical/_r/-/data/source-year-labels.csv) · [Census H-1 workbook](https://www2.census.gov/programs-surveys/cps/tables/time-series/historical-income-households/h01ar.xlsx)

The main CSV retains its seven columns and contains 61 observations for 59 years. `Number (thousands)` counts households as of March of the following year. `Lowest`, `Second`, `Third` and `Fourth` are upper quintile limits; `Top 5 percent` is the lower threshold for that group. All five income columns are inflation-adjusted dollars.

Census publishes two methodological variants for both 2013 and 2017. **Both observations are retained**, in source order. The companion labels file maps each main-file data row (counting from 1, excluding the header) to Census's original year label and footnote markers. The chart uses the first listed variant for each year. See [Census's historical footnotes](https://www.census.gov/topics/income-poverty/income/guidance/cps-historic-footnotes.html) before comparing across changes in survey processing or population controls.

## Revisions and comparability

The December 2026 refresh replaces the entire income series with Census's published **2025-dollar** section. The previous CSV ended in 2018 and mixed an older inflation-adjusted series with later additions; its metadata incorrectly said 2016 dollars. Earlier values have therefore changed. Census's current workbook also rounds and revises historical estimates. Do not splice the old file and this release or interpret their differences as new income growth.

The source uses C-CPI-U for 2000–2025 and R-CPI-U-RS before 2000. `Year` now contains four-digit calendar years as its existing schema requires; original footnote labels remain available in the companion file. These survey estimates have sampling and nonsampling error and methodological breaks; the displayed line is not a claim that every year is strictly comparable.

## Source and licence

Source: **US Census Bureau, Current Population Survey, 1968–2026 Annual Social and Economic Supplements, Table H-1**, downloaded 10 December 2026. [Historical household income tables](https://www.census.gov/data/tables/time-series/demo/income-poverty/historical-income-households.html) · [2026 technical documentation](https://www2.census.gov/programs-surveys/cps/techdocs/cpsmar26.pdf).

Census Bureau statistical data are US federal government works in the public domain. [Census copyright policy](https://www2.census.gov/foia/ds_policies/ds027.pdf). Please credit the Census Bureau; this repackaging does not imply its endorsement.

## Updates and reproduction

This is a **frozen snapshot** retrieved on 10 December 2026. The original workbook and its SHA-256 manifest are retained in the repository's `archive/` directory. Run `pip install -r scripts/requirements.txt`, then `python scripts/build.py` to reproduce the CSVs offline and `python scripts/test_build.py` to check the snapshot.

The manual refresh workflow fetches the same reviewed dollar vintage, checks every historical year's observation count, runs the shared DataPressr data gate before committing, and refuses a new dollar base until its metadata and tests are reviewed. It has no automatic schedule.
