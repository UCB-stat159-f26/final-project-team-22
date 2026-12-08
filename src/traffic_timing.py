"""Timestamp conversion for the Berkeley traffic timing analysis."""
import pandas as pd

LOCAL_ZONE = "America/Los_Angeles"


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
