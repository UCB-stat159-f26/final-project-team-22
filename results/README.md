# Results and figures

Every file here is created by a notebook in `notebooks/`. Do not edit them by hand; re-run the notebook instead. Output tables and figures are grouped by project question in `results/q03/` through `results/q06/` and `figures/q03/` through `figures/q06/`.

## Question 05: night and weekend traffic stops

| File | What it contains |
|---|---|
| [`q05/stops_by_period.csv`](q05/stops_by_period.csv) | Number and share of traffic stops in each of the 4 time periods |
| [`q05/outcome_counts.csv`](q05/outcome_counts.csv), [`q05/outcome_percent.csv`](q05/outcome_percent.csv) | Outcome (arrest / citation / warning / other) by time period |
| [`q05/reason_counts.csv`](q05/reason_counts.csv), [`q05/reason_percent.csv`](q05/reason_percent.csv) | Stop reason (moving / equipment / non-moving) by time period |
| [`q05/logit_odds_ratios.csv`](q05/logit_odds_ratios.csv) | Logistic regression: odds of citation or arrest by period, controlling for reason and stop type |
| [`q05/outcome_percent_by_hour.csv`](q05/outcome_percent_by_hour.csv) | Outcome shares for each hour of the day |
| [`q05/sensitivity_night_window.csv`](q05/sensitivity_night_window.csv) | Results with different definitions of "late night" |
| [`q05/sensitivity_by_year.csv`](q05/sensitivity_by_year.csv) | Results for each year separately |
| `../figures/q05/outcomes_by_period.png` | Stacked bar: outcomes by period |
| `../figures/q05/reasons_by_period.png` | Stacked bar: stop reasons by period |
| `../figures/q05/odds_ratios.png` | Adjusted odds ratios with 95% CIs |
| `../figures/q05/outcome_share_by_hour.png` | Citation vs warning share by hour |

## Question 06: collisions, traffic calls and traffic stops by street

| File | What it contains |
|---|---|
| [`q06/event_counts.csv`](q06/event_counts.csv) | Total collisions, traffic calls and traffic stops, 2021-2023 |
| [`q06/counts_by_street.csv`](q06/counts_by_street.csv) | The three counts for every street |
| [`q06/spearman_streets.csv`](q06/spearman_streets.csv) | Spearman correlations between the three counts across streets |
| [`q06/top20_ratio.csv`](q06/top20_ratio.csv) | Stops per collision for the 20 streets with the most collisions |
| [`q06/spearman_grid_2024_2026.csv`](q06/spearman_grid_2024_2026.csv) | Map-grid check: collisions vs stops, 2024-2026 |
| [`q06/sensitivity.csv`](q06/sensitivity.csv) | Correlations with other thresholds and for each year |
| `../figures/q06/streets_scatter.png` | Scatter plots: stops vs collisions and stops vs calls |
| `../figures/q06/stops_per_collision.png` | Bar chart: stops per collision by street |
| `../figures/q06/grid_maps_2024_2026.png` | Grid maps of collisions and traffic stops |

## Questions 03 and 04: Berkeley traffic timing

| Analysis | Figure | Tables |
|---|---|---|
| [03 · Collisions and traffic stops](../notebooks/03_collisions_and_traffic_stops.ipynb) | [Weekday and weekend profiles](../figures/q03/collisions_and_stops.png) | [Data check](q03/data_check.csv), [hourly shares](q03/hourly_shares.csv), [peak hours](q03/peak_hours.csv) |
| [04 · Traffic calls and collisions](../notebooks/04_traffic_calls_and_collisions.ipynb) | [Hourly profiles](../figures/q04/collisions_and_calls.png) | [Data check](q04/data_check.csv), [call category audit](q04/call_category_audit.csv), [hourly shares](q04/hourly_shares.csv), [peak hours](q04/peak_hours.csv) |
