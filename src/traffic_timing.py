"""Time conversion and record selection for the Berkeley timing analysis."""
import pandas as pd

LOCAL_ZONE = "America/Los_Angeles"
CALL_TYPES = {
    "CFS TRFHAZ - Traffic Hazard",
    "CFS 23103 - Reckless Vehicle",
}
PHONE_SOURCES = {"911 Call", "Telephone"}


def collision_time(epoch_ms: pd.Series) -> pd.Series:
    """Convert a Series of UTC epoch milliseconds to Berkeley wall-clock times.

    Return a datetime Series with the original index. Missing values remain NaT.
    """
    values = pd.to_numeric(epoch_ms, errors="coerce")
    return pd.to_datetime(values, unit="ms", utc=True).dt.tz_convert(LOCAL_ZONE).dt.tz_localize(None)


def stop_time(dates: pd.Series, times: pd.Series) -> pd.Series:
    """Combine aligned MM/DD/YYYY and HH:MM string Series from Stop Data.

    Return a Berkeley wall-clock datetime Series. Invalid entries become NaT.
    """
    return pd.to_datetime(dates + " " + times, format="%m/%d/%Y %H:%M", errors="coerce")


def call_time(timestamps: pd.Series) -> pd.Series:
    """Convert an offset-bearing CreateDatetime string Series to Berkeley time.

    Return a wall-clock datetime Series. Missing offsets or invalid values become NaT.
    """
    offset_rows = timestamps.str.contains(r"(?:Z|[+-]\d{2}:?\d{2})$", na=False)
    parsed = pd.to_datetime(timestamps.where(offset_rows), format="ISO8601", utc=True, errors="coerce")
    return parsed.dt.tz_convert(LOCAL_ZONE).dt.tz_localize(None)


def traffic_stops(stops: pd.DataFrame) -> pd.DataFrame:
    """Filter a Stop Data frame with a parsed local_time column.

    Return timed Berkeley vehicle or bicycle stops with a traffic violation,
    one row per stop ID. Raise if an eligible ID has conflicting times.
    """
    eligible = stops.loc[
        stops["City"].eq("BERKELEY")
        & stops["TypeOfStopDesc"].isin(["Vehicular Stop", "Bicycle Stop"])
        & stops["TrafficViolationType"].fillna("").str.strip().ne("")
        & stops["LEA_Record_ID"].fillna("").str.strip().ne("")
        & stops["local_time"].notna()
    ]
    if eligible.groupby("LEA_Record_ID")["local_time"].nunique().gt(1).any():
        raise ValueError("A stop ID has conflicting local timestamps")
    return eligible.drop_duplicates("LEA_Record_ID")


def traffic_calls(calls: pd.DataFrame) -> pd.DataFrame:
    """Filter a Calls for Service frame with a parsed local_time column.

    Return timed Berkeley Traffic Hazard and Reckless Vehicle records whose
    source is 911 Call or Telephone.
    """
    return calls.loc[
        calls["City"].eq("BERKELEY")
        & calls["Call Type"].isin(CALL_TYPES)
        & calls["Source"].isin(PHONE_SOURCES)
        & calls["local_time"].notna()
    ]


def common_dates(first: pd.Series, second: pd.Series) -> tuple[pd.Timestamp, pd.Timestamp]:
    """Find the inclusive date overlap of two local datetime Series.

    Return (first_date, last_date) as midnight Timestamps. Raise if either
    series is empty of valid times or if the ranges do not overlap.
    """
    if not first.notna().any() or not second.notna().any():
        raise ValueError("No shared date range")
    start = max(first.min().normalize(), second.min().normalize())
    end = min(first.max().normalize(), second.max().normalize())
    if start > end:
        raise ValueError("No shared date range")
    return start, end


def hourly_profile(times: pd.Series) -> pd.DataFrame:
    """Summarize a local datetime Series into 24 rows, one per hour.

    Return a frame with hour, count, and share of valid records. Include zero
    counts for empty hours and raise if there are no valid times.
    """
    counts = times.dt.hour.value_counts().reindex(range(24), fill_value=0)
    if not counts.sum():
        raise ValueError("No valid hours to summarize")
    return pd.DataFrame({"hour": range(24), "count": counts.to_numpy(),
                         "share": counts.to_numpy() / counts.sum()})
