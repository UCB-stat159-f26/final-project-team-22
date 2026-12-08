"""Unit tests for src/traffic_stops.py (Question 05)."""

import numpy as np
import pandas as pd
import pytest

from src.traffic_stops import (
    add_stop_datetime,
    assign_time_period,
    chi_square_summary,
    classify_outcome,
    filter_traffic_stops,
)


def test_add_stop_datetime_parses_and_drops_bad_rows():
    """Check that valid dates get the right hour and weekday and unparseable rows are dropped."""
    df = pd.DataFrame(
        {"StopDate": ["09/21/2024", "09/23/2024", "bad"],
         "StopTime": ["23:15", "08:00", "10:00"]}
    )
    out = add_stop_datetime(df)
    assert len(out) == 2
    assert out["hour"].tolist() == [23, 8]
    # 2024-09-21 is a Saturday, 2024-09-23 a Monday
    assert out["weekday"].tolist() == [5, 0]


def test_assign_time_period_labels():
    """Check the four period labels with the default 22:00-06:00 window, including the 22:00 and 06:00 boundaries."""
    hours = [23, 3, 12, 22, 5, 6]
    weekdays = [0, 6, 6, 5, 2, 2]
    labels = assign_time_period(hours, weekdays).tolist()
    assert labels == [
        "Weekday late night",
        "Weekend late night",
        "Weekend daytime",
        "Weekend late night",
        "Weekday late night",
        "Weekday daytime",
    ]


def test_assign_time_period_window_not_wrapping_midnight():
    """Check a late-night window that does not cross midnight (00:00-05:00)."""
    labels = assign_time_period([0, 4, 5, 23], [1, 1, 1, 1], night_start=0, night_end=5).tolist()
    assert labels == [
        "Weekday late night",
        "Weekday late night",
        "Weekday daytime",
        "Weekday daytime",
    ]


def test_assign_time_period_rejects_bad_hours():
    """Check that out-of-range hours or weekdays raise ValueError."""
    with pytest.raises(ValueError):
        assign_time_period([25], [0])
    with pytest.raises(ValueError):
        assign_time_period([1], [7])


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("Verbal warning", "Warning"),
        ("Written warning", "Warning"),
        ("Citation for infraction", "Citation"),
        ("In-field cite and release", "Citation"),
        ("Citation for infraction| Verbal warning", "Citation"),
        ("Custodial arrest without warrant| Citation for infraction", "Arrest"),
        ("No action", "No action / other"),
        ("Psychiatric hold (W&I Code 5150 or 5585.20)", "No action / other"),
        (None, "No action / other"),
        (np.nan, "No action / other"),
    ],
)
def test_classify_outcome(raw, expected):
    """Check outcome mapping, the Arrest > Citation > Warning priority for multiple results, and missing values."""
    assert classify_outcome(raw) == expected


def test_filter_traffic_stops():
    """Check that only rows with a traffic violation reason are kept."""
    df = pd.DataFrame({"TrafficViolationType": ["Moving violation", None, "Equipment violation"]})
    out = filter_traffic_stops(df)
    assert len(out) == 2
    assert out["TrafficViolationType"].notna().all()


def test_chi_square_summary_independent_and_dependent():
    """Check chi-square output and Cramer's V for a fully independent and a fully dependent table."""
    independent = [[50, 50], [50, 50]]
    res = chi_square_summary(independent)
    assert res["n"] == 200
    assert res["cramers_v"] == pytest.approx(0.0)
    assert res["p_value"] == pytest.approx(1.0)

    dependent = [[100, 0], [0, 100]]
    res = chi_square_summary(dependent)
    assert res["p_value"] < 1e-10
    assert res["cramers_v"] > 0.9


def test_chi_square_summary_rejects_1d():
    """Check that a 1-D input raises ValueError."""
    with pytest.raises(ValueError):
        chi_square_summary([1, 2, 3])
