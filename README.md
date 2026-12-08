# Berkeley Police Traffic and Enforcement Analysis

This STAT 159/259 project uses public Berkeley Police Department records to
study when and where traffic collisions, traffic-related calls for service, and
traffic stops occur. It also examines how the recorded reasons and outcomes of
traffic stops vary by time of day and day of week.

The analyses use shared files from the Berkeley Police Transparency Hub.
See the [data inventory and codebook](data/README.md) for the source files
and definitions. Analysis windows, filters, and counting units are documented
in each notebook.

## Research questions

| Question | Analysis |
| --- | --- |
| 01 | Stop duration by call-for-service status. Python notebook in development. |
| 02 | Race distribution by gender among people subjected to police force. Python notebook in development. |
| 03 | [When do collisions and traffic stops peak on weekdays and weekends?](notebooks/03_collisions_and_traffic_stops.ipynb) |
| 04 | [How do the hourly patterns of traffic phone calls and collisions compare?](notebooks/04_traffic_calls_and_collisions.ipynb) |
| 05 | [How do reasons and outcomes differ for late-night and weekend traffic stops?](notebooks/05_late_night_weekend_stops.ipynb) |
| 06 | [Do streets with more collisions and traffic calls also have more traffic stops?](notebooks/06_where_collisions_calls_stops.ipynb) |

The [results index](results/README.md) links to the figures and summary tables
for questions 03 through 06. The data describe recorded events and enforcement
activity. Read the notebook's definitions before comparing counts across
questions.

## Run the current analyses

From the repository root, create and activate a Python environment. The example
keeps the environment alongside the repository.

```bash
python3 -m venv ../team22-env
source ../team22-env/bin/activate
python -m pip install jupyterlab pandas numpy matplotlib scipy statsmodels pytest
python -m pytest
jupyter lab
```

Open a notebook in `notebooks/` and select **Run All Cells**. Each notebook
reads the shared CSVs in `data/` and saves its outputs in its numbered folder
under `figures/` and `results/`. The repository includes the current CSVs, so
the notebooks can use the same snapshots as their teammates.

## Repository layout

| Path | Contents |
| --- | --- |
| [`data/`](data/README.md) | Shared source data and column definitions |
| [`notebooks/`](notebooks/) | Research question, methods, figures, and interpretation for each analysis |
| [`src/`](src/) | Reusable analysis functions |
| [`tests/`](tests/) | Unit tests for the analysis functions |
| [`figures/`](figures/) | Generated figures grouped by question |
| [`results/`](results/README.md) | Generated tables grouped by question and an output index |

For questions 01 and 02, add `01_<topic>.ipynb` or `02_<topic>.ipynb` in
`notebooks/`. Use the matching question folder for any generated figures and
tables, and add links to the applicable output in the results index.
