# Dataset catalog

This inventory describes the 24 data files currently tracked under `datasets/`. Grouping is by file name and apparent subject. Dataset schemas, row counts, origins, licensing and notebook-to-dataset relationships have not been fully verified.

## Cricket / IPL

| File | Apparent subject |
|---|---|
| [IPL_Ball_by_Ball_2008_2022.csv](datasets/cricket/IPL_Ball_by_Ball_2008_2022.csv) | Ball-by-ball cricket data |
| [deliveries.csv](datasets/cricket/deliveries.csv) | Delivery records |
| [ipl-matches.csv](datasets/cricket/ipl-matches.csv) | Match records |
| [matches.csv](datasets/cricket/matches.csv) | Match records |
| [batter.csv](datasets/cricket/batter.csv) | Batting data |
| [batsman_runs_ipl.csv](datasets/cricket/batsman_runs_ipl.csv) | Batting runs |
| [batsman_season_record.csv](datasets/cricket/batsman_season_record.csv) | Seasonal batting data |
| [kohli_ipl.csv](datasets/cricket/kohli_ipl.csv) | Player data |

Suggested practice: grouped summaries, seasonal trends and joining match and delivery tables after checking the join keys and coverage.

## Movies / entertainment

| File | Apparent subject |
|---|---|
| [movies.csv](datasets/movies/movies.csv) | Movies |
| [bollywood.csv](datasets/movies/bollywood.csv) | Bollywood films |
| [bollywood.xlsx](datasets/movies/bollywood.xlsx) | Bollywood Excel data |
| [imdb-top-1000.csv](datasets/movies/imdb-top-1000.csv) | IMDb movie data |

Suggested practice: category summaries, missing-value investigation and rating distributions where supported by the columns.

## Introductory data science

| File | Apparent subject |
|---|---|
| [iris.csv](datasets/intro-data-science/iris.csv) | Iris observations |
| [titanic.csv](datasets/intro-data-science/titanic.csv) | Titanic passenger data |
| [diabetes.csv](datasets/health/diabetes.csv) | Diabetes-related data |

Suggested practice: descriptive statistics, data quality checks and visual exploration. Health-related examples are educational datasets, not diagnostic tools.

## Education / transactions

| File | Apparent subject |
|---|---|
| [students.csv](datasets/education/students.csv) | Student records |
| [courses.csv](datasets/education/courses.csv) | Courses |
| [courses.xlsx](datasets/education/courses.xlsx) | Course spreadsheet |
| [subs.csv](datasets/transactions/subs.csv) | Subscription or subscriber data |
| [expense_data.csv](datasets/transactions/expense_data.csv) | Expenses |
| [reg-month1.csv](datasets/education/reg-month1.csv) | Registration data, month 1 |
| [reg-month2.csv](datasets/education/reg-month2.csv) | Registration data, month 2 |

Suggested practice: joining lookup tables, checking key uniqueness, concatenating monthly records and grouped summaries.

## Historical COVID-19 time series

| File | Apparent subject |
|---|---|
| [time_series_covid19_confirmed_global.csv](datasets/historical-covid/time_series_covid19_confirmed_global.csv) | Historical confirmed cases |
| [time_series_covid19_deaths_global.csv](datasets/historical-covid/time_series_covid19_deaths_global.csv) | Historical reported deaths |

Suggested practice: reshape wide time-series tables, parse dates, check cumulative values and plot historical trends. Do not treat these files as current surveillance information.

## Missing notebook inputs

The Matplotlib fundamentals notebook references three files not included in the original repository: `sharma-kohli.csv`, `vk.csv` and `gayle-175.csv`. These are not counted above. The original files are required in `datasets/cricket/` to reproduce those examples.

## Provenance and responsible reuse

Original source URLs, publishers, dataset versions and redistribution licenses have not been established for these files. Public GitHub availability does not imply permission to redistribute data. Confirm the source and reuse rights before publishing further copies or derivative datasets. Avoid sharing identifiable personal information.

For each verified dataset, record:

- Original dataset title, publisher and source URL
- Data version or download date
- License and attribution requirements
- Schema, dimensions, missing-value conventions and any cleaning performed

The suggested analyses above are practice ideas, not completed findings. Three datasets have new worked-example notebooks with observed dimensions, cleaning steps and findings: [case studies](case-studies/README.md). Upstream sources and licenses remain unverified.
