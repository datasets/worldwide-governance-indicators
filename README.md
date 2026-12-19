The World Bank's governance scores for the United States fell to their lowest on record in 2025 on all six measures it tracks. Its score for voice and accountability went from 80 out of 100 in 2015 to 70, rule of law from 82 to 72 and control of corruption from 73 to 66. This dataset gives the six Worldwide Governance Indicators (voice and accountability, political stability, government effectiveness, regulatory quality, rule of law and control of corruption) for 216 economies from 1996 to 2025, from the World Bank.

## What stands out

- **The best governed, by these measures, are small rich democracies.** On control of corruption Denmark (94), Finland (91), Switzerland (88), Singapore (88) and Sweden (88) score highest; South Sudan (6), Somalia (14), Yemen (14), Syria (15) and Eritrea (16) lowest.
- **Voice and accountability fell most since 2015 in Nicaragua, Hong Kong, Afghanistan, Burkina Faso and Mali**, each by 18 to 21 points; it is lowest in Eritrea, Afghanistan and North Korea.
- **Other countries have slipped too.** Between 2015 and 2025, voice and accountability fell from 66 to 55 in India, 66 to 57 in Hungary, 49 to 37 in Türkiye and 43 to 31 in Russia.

## Data

- `data/latest.csv`: each economy's six 0-100 scores in 2025.
- `data/wgi.csv`: one row per economy, year and indicator (about 34,000 rows): the governance estimate (roughly -2.5 to 2.5) and its standard error, the 0-100 score with its 90% confidence bounds, and the number of data sources.

The indicators combine dozens of surveys of firms, citizens and experts, and assessments by think tanks, NGOs and international organisations, into one score per dimension; they measure perceptions, not outcomes, and each comes with a margin of error, so small differences between countries or years are not meaningful. The 0-100 score is the World Bank's absolute scale, anchored to fixed reference points so that it can be compared over time; it is not a percentile rank. The estimate is re-centred every year, so use it to compare countries within a year. For the US, the 2015 and 2025 confidence intervals do not overlap for voice and accountability or rule of law, but do for control of corruption. The series is every two years from 1996 to 2002 and yearly from 2002; the World Bank revises past values with each release.

## Source and licence

World Bank, [Worldwide Governance Indicators](https://www.worldbank.org/en/publication/worldwide-governance-indicators) (Kaufmann, Kraay and Mastruzzi), via the [Data360 API](https://data360.worldbank.org/en/dataset/WB_WGI). World Bank data are licensed [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by). Please credit the World Bank, Worldwide Governance Indicators.

## Upkeep

Updated monthly. A scheduled job (`scripts/build.py`) fetches the indicators, rebuilds both files and commits them when the data has changed, after a data check. The World Bank publishes a new edition each autumn.
