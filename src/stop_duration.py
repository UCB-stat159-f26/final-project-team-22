"""Stop-duration summaries used in Question 01."""

import pandas as pd


def summarize_duration_by_type(stops: pd.DataFrame) -> pd.DataFrame:
    """Return counts, medians, and shares by stop type and call status.

    The input contains one row per stop with a harmonized StopType, a
    call-status Group, and a StopDuration in minutes. Shares use the number
    of stops with a recorded type in each call-status group as the denominator.
    """
    summary = (
        stops.groupby(["StopType", "Group"], observed=True)["StopDuration"]
        .agg(n="size", median_minutes="median")
        .reset_index()
    )
    group_counts = summary.groupby("Group", observed=True)["n"].transform("sum")
    return summary.assign(share_within_call_status=summary["n"] / group_counts)
