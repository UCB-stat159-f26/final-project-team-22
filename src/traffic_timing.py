"""Timestamp conversion for the Berkeley traffic timing analysis."""
import pandas as pd

LOCAL_ZONE = "America/Los_Angeles"


def collision_time(epoch_ms: pd.Series) -> pd.Series:
    """Convert a Series of UTC epoch milliseconds to Berkeley wall-clock times.

    Return a datetime Series with the original index. Missing values remain NaT.
    """
    values = pd.to_numeric(epoch_ms, errors="coerce")
    return pd.to_datetime(values, unit="ms", utc=True).dt.tz_convert(LOCAL_ZONE).dt.tz_localize(None)
