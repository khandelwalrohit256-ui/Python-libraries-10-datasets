# Python Data Analysis & Visualization

Hands-on Jupyter notebook practice with Python's scientific computing and data analysis libraries, using small examples and real-world-style datasets to build a foundation for data science and machine learning.

**12 notebooks** · **24 data files (22 CSV, 2 Excel)** · **NumPy, Pandas, Matplotlib, Seaborn and Plotly**

## Skills covered

| Area | Focus |
|---|---|
| Numerical computing | NumPy array operations, sorting and advanced array exercises |
| Data manipulation | Pandas Series and DataFrames, grouping, merging, hierarchical indexes and vectorized operations |
| Data visualization | Matplotlib and Seaborn plotting practice, with Plotly examples |
| Dataset practice | Tabular data from sports, movies, education, expenses and introductory data science |

## Notebook guide

The following is a suggested reading order for the existing practice notebooks. Select a link to preview its saved code and outputs.

| # | Notebook | Topic |
|---|---|---|
| 1 | [NumPy fundamentals](numpytutorial.ipynb) | Introductory numerical computing |
| 2 | [Advanced NumPy](Advancenumpytutorial.ipynb) | Further array exercises |
| 3 | [NumPy tricks](Numpytrics.ipynb) | Array operations and sorting |
| 4 | [Pandas fundamentals](pandastutorial.ipynb) | Core Pandas practice |
| 5 | [Pandas DataFrames](dataframepandas.ipynb) | Tabular data manipulation |
| 6 | [GroupBy in Pandas](GroupBy_Object_in_Pandas.ipynb) | Grouping and aggregation |
| 7 | [Merging, joining and concatenation](merging_joining_concatinating_pandas.ipynb) | Combining data |
| 8 | [MultiIndex](MultiIndex_Series_and_DataFrames.ipynb) | Hierarchical indexes |
| 9 | [Vectorized operations](Vectorized_String_Operations.ipynb) | String and pivot-table exercises |
| 10 | [Matplotlib fundamentals](matplotlib1.ipynb) | Plotting practice |
| 11 | [Advanced Matplotlib](Advance_matplotlib.ipynb) | Advanced plots, including scatter plots |
| 12 | [Seaborn visualization](plottingusingSeaborn.ipynb) | Relational plots and Plotly examples |

## Dataset catalog

See [DATASETS.md](DATASETS.md) for the file-by-file inventory and suggested analysis directions. These are datasets available in the repository, not a claim that 24 standalone analyses have been completed.

| Domain | Files |
|---|---:|
| Cricket / IPL | 8 |
| Movies / entertainment | 4 |
| Introductory data science | 3 |
| Education / transactions | 7 |
| Historical COVID-19 time series | 2 |

## Getting started

Use Python 3.10 or newer as a starting point. The original notebooks were developed interactively; exact compatible package versions have not yet been established through clean execution.

```bash
git clone https://github.com/khandelwalrohit256-ui/Python-libraries-10-datasets.git
cd Python-libraries-10-datasets
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- macOS / Linux: `source .venv/bin/activate`

Install the baseline dependencies and launch JupyterLab:

```bash
python -m pip install -r requirements.txt
jupyter lab
```

Open a notebook from the table above, select the Python environment, and run cells from top to bottom. Work from the repository root to preserve existing relative dataset paths. Some examples may need Internet access, extra packages, path adjustments or compatibility fixes.

## Repository layout

```text
Python-libraries-10-datasets/
├── *.ipynb          # Python library practice notebooks
├── *.csv, *.xlsx    # Local example datasets
├── README.md        # Portfolio overview and notebook index
├── DATASETS.md      # Data inventory and provenance notes
├── requirements.txt # Baseline notebook dependencies
└── .gitignore       # Local development exclusions
```

The original notebook and dataset filenames are preserved to avoid breaking existing file references.

## Project status

This repository is a **learning and exploratory practice collection**, not a set of validated end-to-end ML projects. Saved notebook outputs are historical and have not been independently reproduced.

- [x] Notebook index and data inventory
- [x] Local setup instructions and baseline dependencies
- [x] Ignore future Jupyter checkpoints and environment files
- [ ] Verify data source attribution and redistribution permissions
- [ ] Test notebook execution in a clean environment
- [ ] Fix environment-specific paths and outdated API usage where needed
- [ ] Develop focused end-to-end EDA case studies with clearly documented findings

For portfolio review, start with the Pandas GroupBy, merging, and visualization notebooks to see the range of data analysis practice.

## Maintainer

[GitHub profile](https://github.com/khandelwalrohit256-ui) · Learning data analysis and building practical foundations for AI/ML.

Dataset sources and redistribution licenses are not verified. See [DATASETS.md](DATASETS.md) before reusing the data.
