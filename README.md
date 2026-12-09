# Berkeley Police Traffic and Enforcement Analysis

[View the report](https://ucb-stat159-f26.github.io/final-project-team-22/) · [Main notebook](main.ipynb)

[![Launch Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-team-22/main?urlpath=lab%2Ftree%2Fnotebooks)

This STAT 159/259 project uses public Berkeley Police Department records to study when and where traffic collisions, traffic-related calls for service, and traffic stops occur. It also examines how the recorded reasons and outcomes of traffic stops vary by time of day and day of week.

The analyses use shared files from the Berkeley Police Transparency Hub. See the [data inventory and codebook](data/README.md) for the source files and definitions. Analysis windows, filters, and counting units are documented in each notebook.

## Research questions

| Question | Analysis |
|------------------------------------|------------------------------------|
| 01 | [Do calls for service result in longer stops?](notebooks/01_stop_data_analysis.ipynb) |
| 02 | [Association between race and sex among people subject to use of force](notebooks/02_sex_race_use_of_force.ipynb) |
| 03 | [When do collisions and traffic stops peak on weekdays and weekends?](notebooks/03_collisions_and_traffic_stops.ipynb) |
| 04 | [How do the hourly patterns of traffic phone calls and collisions compare?](notebooks/04_traffic_calls_and_collisions.ipynb) |
| 05 | [How do reasons and outcomes differ for late-night and weekend traffic stops?](notebooks/05_late_night_weekend_stops.ipynb) |
| 06 | [Do streets with more collisions and traffic calls also have more traffic stops?](notebooks/06_where_collisions_calls_stops.ipynb) |

The [results index](results/README.md) links to the figures and summary tables for questions 01 and 03 through 06. The data describe recorded events and enforcement activity. Read the notebook's definitions before comparing counts across questions.

## Run the current analyses

Binder opens the notebooks in JupyterLab using the repository's environment. Open an analysis notebook and select **Run All Cells**. The first launch may take several minutes.

With Conda installed, run these commands from the repository root:

``` bash
make env
make all
```

`make env` creates or updates the `team22-berkeley` environment. `make all` runs the tests and executes the notebooks in filename order. Use `make test` or `make notebooks` to run either step separately.

For interactive use, launch `conda run -n team22-berkeley jupyter lab` and select **Run All Cells** in the notebook you want to run. Each notebook reads the shared CSVs in `data/` and saves outputs under `figures/` and `results/`. Batch execution uses a temporary directory for the executed notebook copies.

## Preview the website

Install [Quarto](https://quarto.org/docs/get-started/) and run one of these commands from the repository root:

``` bash
quarto preview  # Open a local site and refresh it as files change
make site       # Render a static build to _site/
```

Run `make all` first if you need to regenerate the figures and tables. Quarto uses the saved outputs when it renders the website.

## Repository layout

| Path | Contents |
|------------------------------------|------------------------------------|
| [`data/`](data/README.md) | Shared source data and column definitions |
| [`notebooks/`](notebooks/) | Research question, methods, figures, and interpretation for each analysis |
| [`src/`](src/) | Reusable analysis functions |
| [`tests/`](tests/) | Unit tests for the analysis functions |
| [`figures/`](figures/) | Generated figures grouped by question |
| [`results/`](results/README.md) | Generated tables grouped by question and an output index |

For questions 01 and 02, add `01_<topic>.ipynb` or `02_<topic>.ipynb` in `notebooks/`. Use the matching question folder for any generated figures and tables, and add links to the applicable output in the results index.

## License

The project contributors' original analysis code, including notebook code, is available under the [MIT License](LICENSE). Original report text and figures are available under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Credit STAT 159 Team 22 when reusing the report or figures.

The raw CSV exports come from the Berkeley Police Transparency Hub. They and other third-party materials are outside the scope of the project licenses. See the [data inventory](data/README.md) for source information and consult the original publisher for applicable terms.