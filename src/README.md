# Source Code

The analysis notebooks import these functions for data preparation, statistical
summaries, and plotting. This keeps shared logic in one place and lets the unit
tests exercise the functions independently.

| Module | Core functions and purpose | Questions |
|---|---|---|
| [`stop_duration.py`](stop_duration.py) | `summarize_duration_by_type` computes counts, median durations, and shares by stop type and call status. | Q01 |
| [`use_of_force.py`](use_of_force.py) | `bonferroni_residual_comparisons` calculates two-sided residual p-values and Bonferroni-adjusted decisions. `unique_subject_incidents` keeps one row per incident–subject pair. | Q02 |
| [`traffic_timing.py`](traffic_timing.py) | `collision_csv_time` and `call_time` convert timestamps. `traffic_stops` and `traffic_calls` filter records. `common_dates`, `hourly_profile`, and `plot_timing` support hourly comparisons. | Q03, Q04 |
| [`traffic_stops.py`](traffic_stops.py) | `assign_time_period` and `classify_outcome` classify records. `chi_square_summary` summarizes contingency-table comparisons. | Q05 |
| [`locations.py`](locations.py) | `normalize_street` and `count_by_street` standardize and count street records. `webmercator_to_latlon` converts map coordinates. | Q06 |

## Usage

From the repository root or in an analysis notebook:

```python
from src.traffic_timing import collision_csv_time
from src.locations import normalize_street
```

Function docstrings document the inputs and return values. See the
[test guide](../tests/README.md) for the corresponding test files. Run
`make test` from the repository root.
