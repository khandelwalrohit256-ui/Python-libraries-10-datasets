# End-to-end exploratory data analysis

Three AI-assisted worked examples for practicing Pandas, NumPy, Matplotlib and Seaborn on the existing repository datasets. Each notebook includes a study question, data-quality audit, cleaning choices, descriptive summaries, a four-panel dashboard, findings, caveats and an independent exercise.

## 01 — IPL match analysis (2008–2022)

[Open notebook](01-ipl-match-analysis.ipynb) · [Input CSV](../datasets/cricket/ipl-matches.csv)

950 match records; 946 have a recorded winner. Mumbai Indians has 131 recorded wins, the largest count by historical team label. These are descriptive observations, not forecasts. Team participation and naming changes affect comparisons.

![Historical IPL dashboard with match counts, team wins, toss outcomes and frequently recorded venues](01-ipl-match-analysis-preview.png)

## 02 — IMDb movie analysis

[Open notebook](02-imdb-movie-analysis.ipynb) · [Input CSV](../datasets/movies/imdb-top-1000.csv)

1,000 movie records, average rating 7.949, Drama represented in 289 films. The sample contains preselected high-rated movies, so conclusions do not generalize to all films.

![IMDb dashboard with ratings distribution, genre counts, release decades and rating versus votes](02-imdb-movie-analysis-preview.png)

## 03 — Expense records analysis

[Open notebook](03-expense-analysis.ipynb) · [Input CSV](../datasets/transactions/expense_data.csv)

277 historical records: 231 expenses and 46 income entries. The dashboard summarizes recorded monthly totals and expense categories, without publishing individual transactions, account labels or notes. Partial months and unverified source information limit interpretation.

![Historical transaction dashboard with monthly totals, category totals, monthly net flow and transaction counts](03-expense-analysis-preview.png)

## Reproduce the analyses

Follow the [repository setup instructions](../README.md#getting-started), open each notebook in JupyterLab, and run all cells from top to bottom. The code resolves the existing data directory from the repository root or a notebook subfolder. The examples were tested by sequentially executing all 15 code cells using Python 3.12 and the pinned numerical and plotting libraries. The dashboard PNGs show the resulting charts. Full fresh-kernel Jupyter testing of the original practice notebooks remains pending.

**Learning next step:** independently reproduce each analysis and complete its final extension exercise. Review the assumptions and be prepared to explain the code before listing the work in an internship portfolio.

Original dataset provenance and redistribution licenses are unverified; consult the [dataset catalog](../DATASETS.md). No raw datasets were changed or duplicated.
