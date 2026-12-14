# Unit Tests

The pytest suite checks reusable functions in [`src/`](../src/README.md).
Tests use small, known inputs with expected results so individual functions
can be checked independently of the full CSV exports.

| Test file | What it checks |
|---|---|
| [`test_stop_duration.py`](test_stop_duration.py) | Median durations, group counts, and denominators for stop-type shares. |
| [`test_use_of_force.py`](test_use_of_force.py) | Incident–subject deduplication, two-sided residual p-values, Bonferroni adjustment, and significance decisions. |
| [`test_traffic_timing.py`](test_traffic_timing.py) | Timestamp conversion, invalid and missing times, filtering, stop deduplication, shared date windows, and hourly shares. |
| [`test_traffic_stops.py`](test_traffic_stops.py) | Stop timestamps, time periods, outcome classification, traffic filtering, and chi-square summaries. |
| [`test_locations.py`](test_locations.py) | Street-name normalization and aliases, intersection counting, and coordinate conversion. |

## Running the tests

From the repository root, create the [project environment](../environment.yml)
with `make env` if needed, then run the full suite:

```bash
make test
```

To run one module in the project environment:

```bash
conda run -n team22-berkeley python -m pytest tests/test_traffic_timing.py -v
```

Use `make all` to run the tests and execute the full set of notebooks.
