# Results and figures

Every file here is created by a notebook in `notebooks/`. Do not edit them by hand; re-run the notebook instead. Files starting with `q1_` come from `05_late_night_weekend_stops.ipynb`; files starting with `q2_` come from `06_where_collisions_calls_stops.ipynb`.

## Q1: night and weekend traffic stops

| File | What it contains |
|---|---|
| `q1_stops_by_period.csv` | Number and share of traffic stops in each of the 4 time periods |
| `q1_outcome_counts.csv`, `q1_outcome_percent.csv` | Outcome (arrest / citation / warning / other) by time period |
| `q1_reason_counts.csv`, `q1_reason_percent.csv` | Stop reason (moving / equipment / non-moving) by time period |
| `q1_logit_odds_ratios.csv` | Logistic regression: odds of citation or arrest by period, controlling for reason and stop type |
| `q1_outcome_percent_by_hour.csv` | Outcome shares for each hour of the day |
| `q1_sensitivity_night_window.csv` | Results with different definitions of "late night" |
| `q1_sensitivity_by_year.csv` | Results for each year separately |
| `../figures/q1_outcomes_by_period.png` | Stacked bar: outcomes by period |
| `../figures/q1_reasons_by_period.png` | Stacked bar: stop reasons by period |
| `../figures/q1_odds_ratios.png` | Adjusted odds ratios with 95% CIs |
| `../figures/q1_outcome_share_by_hour.png` | Citation vs warning share by hour |

## Q2: collisions, traffic calls and traffic stops by street

| File | What it contains |
|---|---|
| `q2_event_counts.csv` | Total collisions, traffic calls and traffic stops, 2021-2023 |
| `q2_counts_by_street.csv` | The three counts for every street |
| `q2_spearman_streets.csv` | Spearman correlations between the three counts across streets |
| `q2_top20_ratio.csv` | Stops per collision for the 20 streets with the most collisions |
| `q2_spearman_grid_2024_2026.csv` | Map-grid check: collisions vs stops, 2024-2026 |
| `q2_sensitivity.csv` | Correlations with other thresholds and for each year |
| `../figures/q2_streets_scatter.png` | Scatter plots: stops vs collisions and stops vs calls |
| `../figures/q2_stops_per_collision.png` | Bar chart: stops per collision by street |
| `../figures/q2_grid_maps_2024_2026.png` | Grid maps of collisions and traffic stops |

## Questions 03 and 04: Berkeley traffic timing

| Analysis | Figure | Tables |
|---|---|---|
| [03 · Collisions and traffic stops](../notebooks/03_collisions_and_traffic_stops.ipynb) | [Weekday and weekend profiles](../figures/traffic_timing/q03_collisions_and_stops.png) | [Data check](traffic_timing/q03_data_check.csv), [hourly shares](traffic_timing/q03_hourly_shares.csv), [peak hours](traffic_timing/q03_peak_hours.csv) |
| [04 · Traffic calls and collisions](../notebooks/04_traffic_calls_and_collisions.ipynb) | [Hourly profiles](../figures/traffic_timing/q04_collisions_and_calls.png) | [Data check](traffic_timing/q04_data_check.csv), [call category audit](traffic_timing/call_category_audit.csv), [hourly shares](traffic_timing/q04_hourly_shares.csv), [peak hours](traffic_timing/q04_peak_hours.csv) |
