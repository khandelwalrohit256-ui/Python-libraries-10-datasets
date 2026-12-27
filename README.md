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
| 1 | [NumPy fundamentals](notebooks/01-numpy/01-numpy-fundamentals.ipynb) | Introductory numerical computing |
| 2 | [Advanced NumPy](notebooks/01-numpy/02-advanced-numpy.ipynb) | Further array exercises |
| 3 | [NumPy tricks](notebooks/01-numpy/03-numpy-operations.ipynb) | Array operations and sorting |
| 4 | [Pandas fundamentals](notebooks/02-pandas/01-pandas-series.ipynb) | Core Pandas practice |
| 5 | [Pandas DataFrames](notebooks/02-pandas/02-pandas-dataframes.ipynb) | Tabular data manipulation |
| 6 | [GroupBy in Pandas](notebooks/02-pandas/03-groupby-aggregation.ipynb) | Grouping and aggregation |
| 7 | [Merging, joining and concatenation](notebooks/02-pandas/04-merging-joining-concatenation.ipynb) | Combining data |
| 8 | [MultiIndex](notebooks/02-pandas/05-multiindex-and-reshaping.ipynb) | Hierarchical indexes |
| 9 | [Vectorized operations](notebooks/02-pandas/06-pivots-strings-datetime.ipynb) | String and pivot-table exercises |
| 10 | [Matplotlib fundamentals](notebooks/03-matplotlib/01-matplotlib-fundamentals.ipynb) | Plotting practice |
| 11 | [Advanced Matplotlib](notebooks/03-matplotlib/02-advanced-matplotlib.ipynb) | Advanced plots, including scatter plots |
| 12 | [Seaborn visualization](notebooks/04-seaborn/01-seaborn-and-plotly.ipynb) | Relational plots and Plotly examples |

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

Python 3.12 is recommended. Core numerical and plotting versions in requirements.txt match the environment used for the partial execution checks below; JupyterLab, Plotly and Excel support are not fully tested yet.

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

Open a notebook from the table above, select the Python environment, and run cells from top to bottom. Local dataset paths are resolved from the cloned repository root, whether Jupyter starts there or in a notebook subfolder. The notebooks that read local files include a setup cell; run it before the data-loading cells. Some examples may need Internet access, extra packages, path adjustments or compatibility fixes.

## Repository layout

```text
Python-libraries-10-datasets/
├── notebooks/
│   ├── 01-numpy/
│   ├── 02-pandas/
│   ├── 03-matplotlib/
│   └── 04-seaborn/
├── datasets/
│   ├── cricket/
│   ├── movies/
│   ├── education/
│   ├── transactions/
│   ├── intro-data-science/
│   ├── health/
│   └── historical-covid/
├── README.md        # Portfolio overview and notebook index
├── DATASETS.md      # Data inventory and provenance notes
├── scripts/validate_notebooks.py # Static notebook and link validation
├── requirements.txt # Baseline notebook dependencies
└── .gitignore       # Local development exclusions
```

Notebooks are numbered and grouped by library. Dataset filenames and contents are preserved; their locations are grouped by domain. The notebook data-loading expressions have been updated for the new paths. Historical outputs are retained for unchanged examples; stale outputs for corrected exercises were cleared.

## Project status

This repository is a **learning and exploratory practice collection**, not a set of validated end-to-end ML projects. Saved notebook outputs are historical and have not been independently reproduced.

- [x] Notebook index and data inventory
- [x] Local setup instructions and baseline dependencies
- [x] Organize and rename notebooks; add learning objectives and practice recaps
- [x] Categorize data files and update notebook paths
- [x] Remove tracked Jupyter checkpoints and ignore future local artifacts
- [ ] Verify data source attribution and redistribution permissions
- [x] Correct selected analysis errors and deprecated APIs
- [x] Add reproducible random seeds, a smaller benchmark and static validation
- [x] Run selected code sequences and targeted regression checks
- [ ] Complete fresh-kernel execution of every notebook
- [ ] Restore three missing cricket data files and check remaining API compatibility
- [ ] Develop focused end-to-end EDA case studies with clearly documented findings

For portfolio review, start with the Pandas GroupBy, merging, and visualization notebooks to see the range of data analysis practice.

## Quality checks

Run the standard-library static validator from the repository root:

```bash
python scripts/validate_notebooks.py
```

It checks notebook JSON, Python syntax, unique cell IDs, empty code cells, local dataset references and README/catalog links. Three missing original cricket files are explicitly reported as known exceptions, not silently ignored. The GitHub Actions workflow runs the same static checks on pushes and pull requests. Passing static validation does **not** mean every notebook executes.

### Partial execution audit

Code cells were executed sequentially in an isolated Python 3.12 environment (NumPy 2.3.5, Pandas 2.2.3, Matplotlib 3.10.8, Seaborn 0.13.2), using the existing local CSVs for Pandas Series and IMDb exercises.

| Scope | Result |
|---|---|
| All three NumPy notebooks | 201 code cells completed |
| Pandas Series | 99 code cells completed |
| GroupBy, IMDb section | 40 code cells completed |
| MultiIndex examples before external data loading | 45 code cells completed |
| Targeted regression checks | 4 passed: movie count, genre ranking, IPL boundaries and log domain |

These were sequential Python code-cell checks, not full JupyterLab execution with notebook output regeneration. Full dataset provenance, all plotting exercises and all remaining notebook sections still require verification.

## Known reproducibility gaps

- [Matplotlib fundamentals](notebooks/03-matplotlib/01-matplotlib-fundamentals.ipynb) references `sharma-kohli.csv`, `vk.csv` and `gayle-175.csv`, none of which were tracked before restructuring. Supply the original files in `datasets/cricket/` to run those examples; other cells can be explored independently.
- Some plots retrieve external datasets through Seaborn or a remote CSV URL.
- The notebooks retain historical outputs; full fresh-kernel execution and dataset source/license verification remain pending.

## Maintainer

[GitHub profile](https://github.com/khandelwalrohit256-ui) · Learning data analysis and building practical foundations for AI/ML.

Dataset sources and redistribution licenses are not verified. See [DATASETS.md](DATASETS.md) before reusing the data.
