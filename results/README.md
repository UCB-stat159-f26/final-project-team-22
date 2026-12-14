---
pagetitle: Results and Figures
---

# Results and figures

The notebooks linked below generate the tables in `results/q01/` through
`results/q06/` and the figures in `figures/q01/` through `figures/q06/`.
To refresh an output, rerun its notebook.


## Question 01: Stop duration by call-for-service status

[Analysis notebook](../notebooks/01_stop_data_analysis.ipynb)

| File | What it contains |
|---|---|
| [`q01/duration_summary.csv`](q01/duration_summary.csv) | Stop counts, mean, quartiles, 95th percentile, maximum, and skewness of duration by group |
| [`q01/mannwhitneyu_result.txt`](q01/mannwhitneyu_result.txt) | Mann–Whitney U statistic, p-value, and probability of superiority |
| [`q01/sensitivity_by_source.csv`](q01/sensitivity_by_source.csv) | The same comparison within each stop export |
| [`q01/duration_by_stop_type.csv`](q01/duration_by_stop_type.csv) | Sample sizes, median durations, and stop-type shares by call status |
| [`../figures/q01/stop_duration_distribution.png`](../figures/q01/stop_duration_distribution.png) | Cumulative distribution and box plots of stop duration by group |
| [`../figures/q01/duration_by_stop_type.png`](../figures/q01/duration_by_stop_type.png) | Median durations by stop type and call status, with sample sizes |

## Question 02: Recorded sex and race in use-of-force records

[Analysis notebook](../notebooks/02_sex_race_use_of_force.ipynb)

| File | What it contains |
|---|---|
| [`q02/contingency_table.csv`](q02/contingency_table.csv) | Race-by-sex counts, totals, and percentage of women |
| [`q02/chi_square_contingency_results.txt`](q02/chi_square_contingency_results.txt) | Chi-square statistic, degrees of freedom, p-value, and Cramér's V |
| [`q02/adjusted_residuals.csv`](q02/adjusted_residuals.csv) | Observed and expected counts of women and adjusted standardized residuals |
| [`q02/sensitivity_pooled_groups.csv`](q02/sensitivity_pooled_groups.csv) | Test repeated after combining the three smallest groups |
| [`q02/bonferroni_residuals.csv`](q02/bonferroni_residuals.csv) | Two-sided residual comparisons with Bonferroni-adjusted p-values |
| [`../figures/q02/sex_by_race.png`](../figures/q02/sex_by_race.png) | Share of women by race and adjusted residuals |

## Question 03: Collisions and traffic stops by hour

[Analysis notebook](../notebooks/03_collisions_and_traffic_stops.ipynb)

| File | What it contains |
|---|---|
| [`q03/data_check.csv`](q03/data_check.csv) | Timestamp coverage and valid record counts |
| [`q03/hourly_shares.csv`](q03/hourly_shares.csv) | Hourly counts and shares on weekdays and weekends |
| [`q03/peak_hours.csv`](q03/peak_hours.csv) | Sample sizes and peak hours by day type |
| [`q03/three_hour_peaks.csv`](q03/three_hour_peaks.csv) | Top two hourly counts and highest-share three-hour windows |
| [`../figures/q03/collisions_and_stops.png`](../figures/q03/collisions_and_stops.png) | Hourly collision and stop profiles by day type |
| [`../figures/q03/hourly_gap_heatmap.png`](../figures/q03/hourly_gap_heatmap.png) | Hourly stop-minus-collision shares by day group |

## Question 04: Traffic phone calls and collisions by hour

[Analysis notebook](../notebooks/04_traffic_calls_and_collisions.ipynb)

| File | What it contains |
|---|---|
| [`q04/data_check.csv`](q04/data_check.csv) | Timestamp coverage and valid record counts |
| [`q04/call_category_audit.csv`](q04/call_category_audit.csv) | Call counts by category and source |
| [`q04/hourly_shares.csv`](q04/hourly_shares.csv) | Hourly counts and shares for calls and collisions |
| [`q04/peak_hours.csv`](q04/peak_hours.csv) | Sample sizes and peak hours |
| [`q04/hourly_shares_by_day_group.csv`](q04/hourly_shares_by_day_group.csv) | Separate hourly counts and shares by day group |
| [`q04/peak_hours_by_day_group.csv`](q04/peak_hours_by_day_group.csv) | Weekday and weekend sample sizes, peak hours, counts, and shares |
| [`../figures/q04/collisions_and_calls.png`](../figures/q04/collisions_and_calls.png) | Hourly traffic phone call and collision profiles |
| [`../figures/q04/collisions_and_calls_by_day_group.png`](../figures/q04/collisions_and_calls_by_day_group.png) | Weekday and weekend profiles on a shared scale |
| [`../figures/q04/hourly_share_gap.png`](../figures/q04/hourly_share_gap.png) | Hourly phone-call-minus-collision shares |

## Question 05: Night and weekend traffic stops

[Analysis notebook](../notebooks/05_late_night_weekend_stops.ipynb)

| File | What it contains |
|---|---|
| [`q05/stops_by_period.csv`](q05/stops_by_period.csv) | Number and share of person-level traffic-stop records by period |
| [`q05/outcome_counts.csv`](q05/outcome_counts.csv), [`q05/outcome_percent.csv`](q05/outcome_percent.csv) | Outcome (arrest / citation / warning / other) by time period |
| [`q05/reason_counts.csv`](q05/reason_counts.csv), [`q05/reason_percent.csv`](q05/reason_percent.csv) | Stop reason (moving / equipment / non-moving) by time period |
| [`q05/logit_odds_ratios.csv`](q05/logit_odds_ratios.csv) | Adjusted odds of citation or arrest by period, with intervals clustered by Stop ID |
| [`q05/outcome_percent_by_hour.csv`](q05/outcome_percent_by_hour.csv) | Outcome shares for each hour of the day |
| [`q05/sensitivity_night_window.csv`](q05/sensitivity_night_window.csv) | Results with different definitions of "late night" |
| [`q05/sensitivity_by_year.csv`](q05/sensitivity_by_year.csv) | Results for each year separately |
| [`../figures/q05/outcomes_by_period.png`](../figures/q05/outcomes_by_period.png) | Stacked bar: outcomes by period |
| [`../figures/q05/reasons_by_period.png`](../figures/q05/reasons_by_period.png) | Stacked bar: stop reasons by period |
| [`../figures/q05/odds_ratios.png`](../figures/q05/odds_ratios.png) | Adjusted odds ratios with 95% CIs |
| [`../figures/q05/outcome_share_by_hour.png`](../figures/q05/outcome_share_by_hour.png) | Citation vs warning share by hour |

## Question 06: Collisions, traffic calls, and traffic stops by street

[Analysis notebook](../notebooks/06_where_collisions_calls_stops.ipynb)

| File | What it contains |
|---|---|
| [`q06/event_counts.csv`](q06/event_counts.csv) | Total collisions, traffic calls and traffic stops, 2021-2023 |
| [`q06/counts_by_street.csv`](q06/counts_by_street.csv) | The three counts for every street |
| [`q06/spearman_streets.csv`](q06/spearman_streets.csv) | Spearman correlations between the three counts across streets |
| [`q06/top20_ratio.csv`](q06/top20_ratio.csv) | Stops per collision for the 20 streets with the most collisions |
| [`q06/spearman_grid_2024_2026.csv`](q06/spearman_grid_2024_2026.csv) | Map-grid check: collisions vs stops, 2024-2026 |
| [`q06/sensitivity.csv`](q06/sensitivity.csv) | Correlations with other thresholds and for each year |
| [`../figures/q06/streets_scatter.png`](../figures/q06/streets_scatter.png) | Scatter plots: stops vs collisions and stops vs calls |
| [`../figures/q06/stops_per_collision.png`](../figures/q06/stops_per_collision.png) | Bar chart: stops per collision by street |
| [`../figures/q06/grid_maps_2024_2026.png`](../figures/q06/grid_maps_2024_2026.png) | Grid maps of collisions and traffic stops |
