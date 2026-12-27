# Dataset catalog

This inventory describes the 24 data files currently tracked at the repository root, excluding Jupyter checkpoints. Grouping is by file name and apparent subject. Dataset schemas, row counts, origins, licensing and notebook-to-dataset relationships have not been fully verified.

## Cricket / IPL

| File | Apparent subject |
|---|---|
| [IPL_Ball_by_Ball_2008_2022.csv](IPL_Ball_by_Ball_2008_2022.csv) | Ball-by-ball cricket data |
| [deliveries.csv](deliveries.csv) | Delivery records |
| [ipl-matches.csv](ipl-matches.csv) | Match records |
| [matches.csv](matches.csv) | Match records |
| [batter.csv](batter.csv) | Batting data |
| [batsman_runs_ipl.csv](batsman_runs_ipl.csv) | Batting runs |
| [batsman_season_record.csv](batsman_season_record.csv) | Seasonal batting data |
| [kohli_ipl.csv](kohli_ipl.csv) | Player data |

Suggested practice: grouped summaries, seasonal trends and joining match and delivery tables after checking the join keys and coverage.

## Movies / entertainment

| File | Apparent subject |
|---|---|
| [movies.csv](movies.csv) | Movies |
| [bollywood.csv](bollywood.csv) | Bollywood films |
| [bollywood.xlsx](bollywood.xlsx) | Bollywood Excel data |
| [imdb-top-1000.csv](imdb-top-1000.csv) | IMDb movie data |

Suggested practice: category summaries, missing-value investigation and rating distributions where supported by the columns.

## Introductory data science

| File | Apparent subject |
|---|---|
| [iris.csv](iris.csv) | Iris observations |
| [titanic.csv](titanic.csv) | Titanic passenger data |
| [diabetes.csv](diabetes.csv) | Diabetes-related data |

Suggested practice: descriptive statistics, data quality checks and visual exploration. Health-related examples are educational datasets, not diagnostic tools.

## Education / transactions

| File | Apparent subject |
|---|---|
| [students.csv](students.csv) | Student records |
| [courses.csv](courses.csv) | Courses |
| [courses.xlsx](courses.xlsx) | Course spreadsheet |
| [subs.csv](subs.csv) | Subscription or subscriber data |
| [expense_data.csv](expense_data.csv) | Expenses |
| [reg-month1.csv](reg-month1.csv) | Registration data, month 1 |
| [reg-month2.csv](reg-month2.csv) | Registration data, month 2 |

Suggested practice: joining lookup tables, checking key uniqueness, concatenating monthly records and grouped summaries.

## Historical COVID-19 time series

| File | Apparent subject |
|---|---|
| [time_series_covid19_confirmed_global.csv](time_series_covid19_confirmed_global.csv) | Historical confirmed cases |
| [time_series_covid19_deaths_global.csv](time_series_covid19_deaths_global.csv) | Historical reported deaths |

Suggested practice: reshape wide time-series tables, parse dates, check cumulative values and plot historical trends. Do not treat these files as current surveillance information.

## Provenance and responsible reuse

Original source URLs, publishers, dataset versions and redistribution licenses have not been established for these files. Public GitHub availability does not imply permission to redistribute data. Confirm the source and reuse rights before publishing further copies or derivative datasets. Avoid sharing identifiable personal information.

For each verified dataset, record:

- Original dataset title, publisher and source URL
- Data version or download date
- License and attribution requirements
- Schema, dimensions, missing-value conventions and any cleaning performed

The suggested analyses above are future practice ideas, not completed findings.
