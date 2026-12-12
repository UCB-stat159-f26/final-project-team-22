import pandas as pd
import pytest

from src.stop_duration import summarize_duration_by_type


def test_duration_summary_keeps_call_status_and_stop_type_separate():
    """Check group counts and medians, including the median of two stops."""
    stops = pd.DataFrame({
        "StopType": ["Pedestrian", "Pedestrian", "Vehicle", "Vehicle"],
        "Group": ["Call-associated", "Call-associated", "Call-associated", "Other"],
        "StopDuration": [10, 30, 8, 6],
    })
    summary = summarize_duration_by_type(stops).set_index(["StopType", "Group"])

    assert len(summary) == 3
    assert summary.loc[("Pedestrian", "Call-associated"), "n"] == 2
    assert summary.loc[("Pedestrian", "Call-associated"), "median_minutes"] == 20
    assert summary.loc[("Vehicle", "Other"), "median_minutes"] == 6
    assert summary.loc[("Pedestrian", "Call-associated"), "share_within_call_status"] == pytest.approx(2 / 3)
    assert summary.loc[("Vehicle", "Other"), "share_within_call_status"] == 1


def test_duration_summary_shares_use_stops_with_known_types():
    """Check that an unclassified stop does not enter a stop-type denominator."""
    stops = pd.DataFrame({
        "StopType": ["Vehicle", None],
        "Group": ["Other", "Other"],
        "StopDuration": [8, 10],
    })
    summary = summarize_duration_by_type(stops)

    assert summary["n"].tolist() == [1]
    assert summary["share_within_call_status"].tolist() == [1]
