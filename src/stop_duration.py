"""Stop-duration summaries used in Question 01."""

import pandas as pd


def summarize_duration_by_type(stops: pd.DataFrame) -> pd.DataFrame:
    """Summarize stop duration by stop type and call status.

    Parameters
    ----------
    stops : pandas.DataFrame
        One row per stop with harmonized StopType, call-status Group, and
        StopDuration in minutes.

    Returns
    -------
    pandas.DataFrame
        Counts, median durations, and shares by stop type and call status.
        Shares use stops with a recorded type in each call-status group as
        the denominator.
    """
    summary = (
        stops.groupby(["StopType", "Group"], observed=True)["StopDuration"]
        .agg(n="size", median_minutes="median")
        .reset_index()
    )
    # Use a separate denominator for each call-status group to compare their composition.
    group_counts = summary.groupby("Group", observed=True)["n"].transform("sum")
    return summary.assign(share_within_call_status=summary["n"] / group_counts)
