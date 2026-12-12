"""Helper functions for analysing Berkeley Police traffic stops by time period.

Used by notebooks/05_late_night_weekend_stops.ipynb.
"""

import numpy as np
import pandas as pd
from scipy import stats

PERIOD_ORDER = [
    "Weekday daytime",
    "Weekday late night",
    "Weekend daytime",
    "Weekend late night",
]

OUTCOME_ORDER = ["Arrest", "Citation", "Warning", "No action / other"]


def add_stop_datetime(df, date_col="StopDate", time_col="StopTime"):
    """Add a parsed stop timestamp plus hour and day-of-week columns.

    Parameters
    ----------
    df : pandas.DataFrame
        Stop data with a date column like "09/23/2024" and a time column
        like "17:15".
    date_col : str, default "StopDate"
        Name of the date column (format MM/DD/YYYY).
    time_col : str, default "StopTime"
        Name of the time column (format HH:MM, 24-hour clock).

    Returns
    -------
    pandas.DataFrame
        A copy of ``df`` with three new columns: ``stop_datetime``
        (datetime64), ``hour`` (int, 0-23) and ``weekday`` (int, Monday=0
        ... Sunday=6). Rows whose date or time cannot be parsed are dropped.
    """
    out = df.copy()
    out["stop_datetime"] = pd.to_datetime(
        out[date_col].astype(str) + " " + out[time_col].astype(str),
        format="%m/%d/%Y %H:%M",
        errors="coerce",
    )
    out = out.dropna(subset=["stop_datetime"])
    out["hour"] = out["stop_datetime"].dt.hour
    out["weekday"] = out["stop_datetime"].dt.dayofweek
    return out


def assign_time_period(hour, weekday, night_start=22, night_end=6):
    """Label each stop as weekday/weekend and daytime/late night.

    Late night is ``night_start``:00 up to (but not including)
    ``night_end``:00, wrapping past midnight. Weekend means the calendar
    day is Saturday or Sunday.

    Parameters
    ----------
    hour : array-like of int
        Hour of the stop, 0-23.
    weekday : array-like of int
        Day of week, Monday=0 ... Sunday=6.
    night_start : int, default 22
        First hour counted as late night.
    night_end : int, default 6
        First hour after late night ends.

    Returns
    -------
    pandas.Series of str
        One of the labels in ``PERIOD_ORDER`` for each stop.

    Raises
    ------
    ValueError
        If any hour is outside 0-23 or any weekday is outside 0-6.
    """
    hour = pd.Series(hour).reset_index(drop=True)
    weekday = pd.Series(weekday).reset_index(drop=True)
    if not hour.between(0, 23).all():
        raise ValueError("hour values must be between 0 and 23")
    if not weekday.between(0, 6).all():
        raise ValueError("weekday values must be between 0 and 6")

    if night_start > night_end:  # window wraps past midnight, e.g. 22 -> 6
        late = (hour >= night_start) | (hour < night_end)
    else:  # window within one day, e.g. 0 -> 5
        late = (hour >= night_start) & (hour < night_end)
    weekend = weekday >= 5
    day_part = np.where(weekend, "Weekend", "Weekday")
    time_part = np.where(late, "late night", "daytime")
    return pd.Series([f"{d} {t}" for d, t in zip(day_part, time_part)])


def classify_outcome(result):
    """Collapse the free-text ResultOfStop field into one outcome category.

    A stop can list several results separated by "|". The most severe one
    wins, in the order Arrest > Citation > Warning > No action / other.

    Parameters
    ----------
    result : str or None
        Raw value of ``ResultOfStop``.

    Returns
    -------
    str
        One of ``OUTCOME_ORDER``.
    """
    if result is None or (isinstance(result, float) and np.isnan(result)):
        return "No action / other"
    text = str(result).lower()
    # Check outcomes from most to least severe so each person row gets one label.
    if "custodial arrest" in text:
        return "Arrest"
    if "citation" in text or "cite and release" in text:
        return "Citation"
    if "warning" in text:
        return "Warning"
    return "No action / other"


def filter_traffic_stops(df, reason_col="TrafficViolationType"):
    """Keep only stops whose stated reason is a traffic violation.

    Parameters
    ----------
    df : pandas.DataFrame
        Stop data.
    reason_col : str, default "TrafficViolationType"
        Column that is filled in only when the stop was for a traffic
        violation (moving, equipment, or non-moving).

    Returns
    -------
    pandas.DataFrame
        The rows of ``df`` where ``reason_col`` is not missing.
    """
    return df[df[reason_col].notna()].copy()


def chi_square_summary(table):
    """Chi-square test of independence with Cramer's V effect size.

    Parameters
    ----------
    table : pandas.DataFrame or 2-D array
        Contingency table of counts (rows = groups, columns = categories).

    Returns
    -------
    dict
        ``chi2`` (float), ``dof`` (int), ``p_value`` (float),
        ``cramers_v`` (float, 0 = no association, 1 = perfect) and
        ``n`` (int, total count).

    Raises
    ------
    ValueError
        If ``table`` is not 2-D or has fewer than 2 rows or 2 columns.
    """
    observed = np.asarray(table, dtype=float)
    if observed.ndim != 2 or min(observed.shape) < 2:
        raise ValueError("table must be 2-D with at least 2 rows and 2 columns")
    chi2, p, dof, _ = stats.chi2_contingency(observed)
    n = observed.sum()
    k = min(observed.shape) - 1
    return {
        "chi2": float(chi2),
        "dof": int(dof),
        "p_value": float(p),
        "cramers_v": float(np.sqrt(chi2 / (n * k))),
        "n": int(n),
    }
