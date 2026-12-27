After inflation, UK goods exports to the EU in 2025 were 14% below 2019, while imports from the EU were back near their 2019 level. UK trade in goods with the EU and the rest of the world, every month since 1997: exports and imports, in cash terms, after inflation and excluding precious metals, from the Office for National Statistics (ONS).

Updated monthly from the ONS trade release (see Upkeep).

## What stands out

- **Exports to the EU have not recovered.** After inflation, UK goods exports to the EU were £183 billion in 2025 (at 2024 prices), 14% below the £212 billion of 2019. Apart from 2024, they were last this low in 2009.
- **Imports from the EU have.** UK goods imports from the EU were £318 billion in 2025 after inflation, 1% below 2019.
- **It is not only the EU.** Exports to the rest of the world also fell after inflation, by 11% from 2019 to 2025, while imports from outside the EU rose 8%. Part of the fall in exports is gold: precious metals made up £16 billion of those exports in 2019 and £3 billion in 2025, in cash terms.
- **The trade gap with the EU has widened**, from £95 billion in 2019 to £139 billion in 2025 in cash terms.

## Data

### data/uk-trade-eu-monthly.csv

One row per month from January 1997 (358 rows to October 2026), `month` being its first day. Twelve columns, all £ million, seasonally adjusted, balance of payments basis:

- `eu_exports`, `eu_imports`, `non_eu_exports`, `non_eu_imports`: current prices (cash).
- the same with `_real`: chained volume measures, i.e. after inflation, at 2024 prices.
- the same with `_ex_precious_metals`: current prices excluding precious metals (including non-monetary gold), which can swing the non-EU figures by billions in a month.

### data/uk-trade-eu-annual.csv

The same twelve series as ONS's annual figures, one row per year from 1997 to 2025.

Values are copied unchanged from the ONS series (CDIDs L87S, L87U, L87M, L87O; LGCN, LGDF, LGEB, LGEU; FSL4, FSL5, FSL7, FSL8, as listed in `datapackage.json`).

## Caveats

- **Goods only.** Services, where UK exports to the EU are large, are not included.
- **There is a break in January 2021.** After the UK left the EU's single market, the tax office (HMRC) stopped surveying traders and began counting customs declarations: from January 2021 for exports to the EU, and from January 2022 for imports from the EU. ONS adjusted its import figures for 2021 and 2022, but [says a break remains](https://www.ons.gov.uk/economy/nationalaccounts/balanceofpayments/articles/impactoftradeingoodsdatacollectionchangesonuktradestatistics/summaryofadjustmentstouktradestatistics) in both series from January 2021. Treat comparisons with 2019 with care.
- **2005-2006 spike.** EU trade figures for these years are inflated by VAT carousel (missing trader) fraud, which ONS includes in its figures.
- **Revisions.** ONS revises recent months in later releases.

## Source and licence

Source: Office for National Statistics, UK trade time series (dataset MRET), https://www.ons.gov.uk/economy/nationalaccounts/balanceofpayments/datasets/tradeingoodsmretsallbopeu2013timeseriesspreadsheet, twelve series downloaded from the ONS time-series pages (release of 11 December 2026) on 19 December 2026. `archive/` holds the twelve series as downloaded and `sources.json` (URLs, sizes, sha256).

Licence: Open Government Licence v3.0. Source: Office for National Statistics licensed under the Open Government Licence v3.0.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) re-fetches the twelve series twice a month and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if a series title changes, a month is missing, or ONS moves the chained volume reference year from 2024. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
