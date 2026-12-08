import unittest

import pandas as pd

from src.traffic_timing import (
    call_time, collision_time, common_dates, hourly_profile, stop_time,
    traffic_calls, traffic_stops,
)


class TimingTests(unittest.TestCase):
    def test_collision_hour(self):
        """Check that a known collision epoch converts to the expected local hour."""
        self.assertEqual(collision_time(pd.Series([1641094680000])).iloc[0].hour, 19)

    def test_call_offsets_and_missing_offset(self):
        """Check summer and winter offsets and reject timestamps without an offset."""
        result = call_time(pd.Series([
            "2026-12-02 04:08:15-08:00", "2025-07-01 04:08:15-07:00",
            "2025-07-01 11:08:15+00:00", "2025-07-01 04:08:15",
        ]))
        self.assertEqual(result.iloc[:3].dt.hour.tolist(), [4, 4, 4])
        self.assertTrue(pd.isna(result.iloc[3]))

    def test_stop_clock_and_deduplication(self):
        """Check local stop times, invalid time exclusion, and stop ID deduplication."""
        times = stop_time(pd.Series(["11/02/2025"] * 3), pd.Series(["01:30", "01:30", ""]))
        frame = pd.DataFrame({
            "City": ["BERKELEY"] * 3, "TypeOfStopDesc": ["Vehicular Stop"] * 3,
            "TrafficViolationType": ["Moving violation"] * 3,
            "LEA_Record_ID": ["a", "a", "b"], "local_time": times,
        })
        self.assertEqual(times.iloc[0].hour, 1)
        self.assertEqual(traffic_stops(frame)["LEA_Record_ID"].tolist(), ["a"])

    def test_phone_sources(self):
        """Check that the two phone sources are kept and officer-initiated records are excluded."""
        frame = pd.DataFrame({
            "City": ["BERKELEY"] * 3, "Call Type": ["CFS TRFHAZ - Traffic Hazard"] * 3,
            "Source": ["Telephone", "Officer Initiated", "911 Call"],
            "local_time": pd.to_datetime(["2025-01-01"] * 3),
        })
        self.assertEqual(traffic_calls(frame).index.tolist(), [0, 2])

    def test_window_and_profile(self):
        """Check inclusive overlap, zero-filled hours, and normalized shares."""
        first = pd.Series(pd.to_datetime(["2025-01-01 03:00", "2025-01-03 23:00"]))
        second = pd.Series(pd.to_datetime(["2025-01-02 02:00", "2025-01-04 05:00"]))
        self.assertEqual(common_dates(first, second),
                         (pd.Timestamp("2025-01-02"), pd.Timestamp("2025-01-03")))
        profile = hourly_profile(first)
        self.assertEqual(len(profile), 24)
        self.assertEqual(profile.loc[3, "share"], 0.5)
        self.assertEqual(profile["share"].sum(), 1)
