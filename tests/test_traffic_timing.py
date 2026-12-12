import pandas as pd

from src.traffic_timing import (
    call_time, collision_csv_time, collision_time, common_dates, hourly_profile, stop_time,
    traffic_calls, traffic_stops,
)


def test_collision_hour():
    """Check that a known collision epoch converts to the expected local hour."""
    assert collision_time(pd.Series([1641094680000])).iloc[0].hour == 19


def test_collision_csv_time_converts_utc_across_dates_and_seasons():
    """Check the CSV format, date rollover, and winter and summer offsets."""
    timestamps = pd.Series(
        ["1/2/2022 3:38:00 AM", "6/10/2022 6:19:00 PM"], index=["winter", "summer"]
    )
    expected = pd.Series(pd.to_datetime(["2022-01-01 19:38", "2022-06-10 11:19"]),
                         index=timestamps.index)
    result = collision_csv_time(timestamps)
    pd.testing.assert_series_equal(result, expected, check_dtype=False)
    assert result.dt.tz is None


def test_collision_csv_time_rejects_missing_and_invalid_strings():
    """Check that blanks, missing values, and malformed dates become NaT."""
    values = pd.Series(["", None, "invalid", "2/30/2022 3:38:00 AM"])
    assert collision_csv_time(values).isna().all()


def test_call_offsets_and_missing_offset():
    """Check summer and winter offsets and reject timestamps without an offset."""
    result = call_time(pd.Series([
        "2026-12-02 04:08:15-08:00", "2025-07-01 04:08:15-07:00",
        "2025-07-01 11:08:15+00:00", "2025-07-01 04:08:15",
    ]))
    assert result.iloc[:3].dt.hour.tolist() == [4, 4, 4]
    assert pd.isna(result.iloc[3])


def test_stop_clock_and_deduplication():
    """Check local stop times, invalid time exclusion, and stop ID deduplication."""
    times = stop_time(pd.Series(["11/02/2025"] * 3), pd.Series(["01:30", "01:30", ""]))
    frame = pd.DataFrame({
        "City": ["BERKELEY"] * 3, "TypeOfStopDesc": ["Vehicular Stop"] * 3,
        "TrafficViolationType": ["Moving violation"] * 3,
        "LEA_Record_ID": ["a", "a", "b"], "local_time": times,
    })
    assert times.iloc[0].hour == 1
    assert traffic_stops(frame)["LEA_Record_ID"].tolist() == ["a"]


def test_phone_sources():
    """Check that the two phone sources are kept and officer-initiated records are excluded."""
    frame = pd.DataFrame({
        "City": ["BERKELEY"] * 3, "Call Type": ["CFS TRFHAZ - Traffic Hazard"] * 3,
        "Source": ["Telephone", "Officer Initiated", "911 Call"],
        "local_time": pd.to_datetime(["2025-01-01"] * 3),
    })
    assert traffic_calls(frame).index.tolist() == [0, 2]


def test_window_and_profile():
    """Check inclusive overlap, zero-filled hours, and normalized shares."""
    first = pd.Series(pd.to_datetime(["2025-01-01 03:00", "2025-01-03 23:00"]))
    second = pd.Series(pd.to_datetime(["2025-01-02 02:00", "2025-01-04 05:00"]))
    assert common_dates(first, second) == (pd.Timestamp("2025-01-02"), pd.Timestamp("2025-01-03"))
    profile = hourly_profile(first)
    assert len(profile) == 24
    assert profile.loc[3, "share"] == 0.5
    assert profile["share"].sum() == 1
