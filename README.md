---
pagetitle: Project Information
---

# Berkeley Police Traffic and Enforcement Analysis

**STAT 159/259 · Fall 2026 · UC Berkeley**

**Team 22** · Jingyi, Charles, and Wutian · [About the Authors](notebooks/about.ipynb)

This STAT 159/259 project uses public Berkeley Police Department records to study when and where traffic collisions, traffic-related calls for service, and traffic stops occur. It also compares stop durations, examines recorded demographics in use-of-force records, and studies how stop reasons and outcomes vary across the week.

Comparing these records helps show when and where reported traffic incidents
and police activity coincide, and how recorded encounters differ by
circumstance. These patterns help identify what the public records can explain
and where additional information, such as traffic volume, is needed.

The analyses use shared files from the [Berkeley Police Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/). See the [data inventory and codebook](data/README.md) for the source files and definitions. Analysis windows, filters, and counting units are documented in each notebook.

## Where to Start

- **Read the findings.** Open the [main report notebook](main.ipynb) for the six research questions, results, and discussion.
- **Explore the data and outputs.** Use the [data inventory](data/README.md) and [results index](results/README.md) to find the source files, figures, and tables.
- **Run the analysis.** Use the Binder badge below or follow [Setup and installation](#setup-and-installation) to run it locally.

**Project website**

[https://ucb-stat159-f26.github.io/final-project-team-22/](https://ucb-stat159-f26.github.io/final-project-team-22/)

**Binder**

[![Launch Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-team-22/main?urlpath=lab%2Ftree%2Fnotebooks)

## Data sources

| Dataset | Research questions |
|---|---|
| [Stop Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/stop-data) | Q01, Q03, Q05, Q06 |
| [Use of Force](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/use-of-force) | Q02 |
| [Collision Data](https://www.arcgis.com/home/item.html?id=fcb1720b81844fed9d2212ffe2f35c74) | Q03, Q04, Q06 |
| [Calls for Service](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/cfs-stats) | Q04, Q06 |

## Research questions

| Question | Analysis |
|------------------------------------|------------------------------------|
| 01 | [Do stops that respond to a call for service last longer than other recorded stops?](notebooks/01_stop_data_analysis.ipynb) |
| 02 | [Is recorded sex associated with recorded race among people who were subject to use of force?](notebooks/02_sex_race_use_of_force.ipynb) |
| 03 | [When do collisions and traffic stops peak on weekdays and weekends?](notebooks/03_collisions_and_traffic_stops.ipynb) |
| 04 | [How do the hourly patterns of traffic phone calls and collisions compare?](notebooks/04_traffic_calls_and_collisions.ipynb) |
| 05 | [How do reasons and outcomes differ for late-night and weekend traffic stops?](notebooks/05_late_night_weekend_stops.ipynb) |
| 06 | [Do streets with more collisions and traffic calls also have more traffic stops?](notebooks/06_where_collisions_calls_stops.ipynb) |

The [results index](results/README.md) links to the figures and summary tables for questions 01 through 06. The data describe recorded events and enforcement activity. Read the notebook's definitions before comparing counts across questions.

## Analysis workflow and validation

1. The analysis notebooks read the CSV snapshots from [data/](data/README.md)
   and use the reusable functions in [src/](https://github.com/UCB-stat159-f26/final-project-team-22/blob/main/src/README.md).
2. The notebooks generate figures and numerical results. The
   [main report](main.ipynb) summarizes the findings using those saved outputs.
3. Quarto renders the site. GitHub Actions builds and publishes it to GitHub Pages.

The [unit tests](https://github.com/UCB-stat159-f26/final-project-team-22/blob/main/tests/README.md) check timestamp conversion, filtering,
deduplication, and statistical summaries using small examples. Q03 and Q04 also
compare converted collision hours against the export's recorded hour. Run
`make all` to test the functions and execute the full analysis.

## Setup and installation

For local setup, install [Conda via Miniforge](https://github.com/conda-forge/miniforge#install)
and make sure Git and Make are available in your terminal. Clone the repository
and create the project environment.

```bash
git clone https://github.com/UCB-stat159-f26/final-project-team-22.git
cd final-project-team-22
make env
```

`make env` creates or updates the `team22-berkeley` Conda environment
using `environment.yml`.

## Run the analyses

From the repository root, run `make all` to run the tests and execute the
notebooks in filename order. Use `make test` or `make notebooks`
to run either step separately.

For interactive use, launch `conda run -n team22-berkeley jupyter lab`
and select **Run All Cells** in the notebook you want to run. The notebooks read
the shared CSVs in `data/` and save outputs under `figures/`
and `results/`. Batch execution uses a temporary directory for the executed notebook copies.

You can also click **Launch Binder** above to open JupyterLab in your browser.
The first launch may take several minutes.

## Preview the website

Install [Quarto](https://quarto.org/docs/get-started/) and run one of these commands from the repository root:

``` bash
quarto preview  # Open a local site and refresh it as files change
make site       # Render a static build to _site/
```

Quarto renders the checked-in notebook outputs. Run `make refresh-notebooks`
before rendering and committing if you change data or analysis code. It executes
the notebooks in place and refreshes figures and tables. `make all` validates
execution in temporary copies and regenerates output files on disk.

## Repository layout

```
final-project-team-22/
├── .github/                   GitHub Pages publishing workflow
├── .gitignore                 Generated files excluded from version control
├── README.md                  Project overview and how to run the analysis
├── main.ipynb                 Main report (summarizes all six questions)
├── environment.yml            Conda environment with all dependencies
├── pytest.ini                 Unit test discovery and import configuration
├── instructions.md            Project requirements
├── Makefile                   make env, make all, make test, make notebooks, make refresh-notebooks, make site
├── _quarto.yml                Website configuration
├── LICENSE                    MIT for code, CC BY 4.0 for text and figures
├── ai-documentation.txt       How each team member used AI tools
├── data/                      Raw CSV exports from the Berkeley Police Transparency Hub
│   └── README.md              Data inventory and column definitions
├── notebooks/                 One analysis notebook per question, plus the About page
│   ├── 01_stop_data_analysis.ipynb
│   ├── 02_sex_race_use_of_force.ipynb
│   ├── 03_collisions_and_traffic_stops.ipynb
│   ├── 04_traffic_calls_and_collisions.ipynb
│   ├── 05_late_night_weekend_stops.ipynb
│   ├── 06_where_collisions_calls_stops.ipynb
│   └── about.ipynb            Contributions and reflections
├── src/                       Reusable Python functions imported by the notebooks
│   ├── README.md               Module overview and usage
│   ├── __init__.py             Package marker
│   ├── stop_duration.py       Stop duration summaries by stop type (Q01)
│   ├── use_of_force.py        Bonferroni-adjusted residual comparisons (Q02)
│   ├── traffic_timing.py      Time conversion and filtering (Q03, Q04)
│   ├── traffic_stops.py       Stop periods, reasons, and outcomes (Q05)
│   └── locations.py           Street name matching (Q06)
├── tests/                     Unit tests for the functions in src/ (run with make test)
│   └── README.md               Test coverage and commands
├── figures/q01/ … q06/        Generated plots (.png), one folder per question
└── results/                   Generated result tables and test output
    ├── README.md              Index of every figure and table
    └── q01/ … q06/             One output directory per question
```

Questions 03 and 04 share the [traffic timing module](https://github.com/UCB-stat159-f26/final-project-team-22/blob/main/src/traffic_timing.py) and its [unit tests](https://github.com/UCB-stat159-f26/final-project-team-22/blob/main/tests/test_traffic_timing.py).

`figures/` holds the plots and `results/` holds the numbers behind them, such as summary tables and test statistics. The analysis notebooks generate both sets of outputs. The main report embeds the saved figures and links to the corresponding result files. The [results index](results/README.md) lists every file and what it contains.

## Team Contributions and Reflections

See the [About notebook](notebooks/about.ipynb) for each team member's
contributions and reflections on the analysis, collaboration, and reproducibility.

## License

The project contributors' original analysis code, including notebook code, is available under the [MIT License](https://github.com/UCB-stat159-f26/final-project-team-22/blob/main/LICENSE). Original report text and figures are available under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Credit STAT 159 Team 22 when reusing the report or figures.

The raw CSV exports come from the Berkeley Police Transparency Hub. They and other third-party materials are outside the scope of the project licenses. See the [data inventory](data/README.md) for source information and consult the original publisher for applicable terms.
