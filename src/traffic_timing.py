"""Time conversion and record selection for the Berkeley timing analysis.

Used by notebooks/03_collisions_and_traffic_stops.ipynb and
notebooks/04_traffic_calls_and_collisions.ipynb.
"""
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import pandas as pd

# All times are converted to Berkeley local (wall-clock) time
LOCAL_ZONE = "America/Los_Angeles"
# Calls for Service categories counted as traffic phone calls in Question 04
CALL_TYPES = {
    "CFS TRFHAZ - Traffic Hazard",
    "CFS 23103 - Reckless Vehicle",
}
# Call sources that represent a member of the public phoning in
PHONE_SOURCES = {"911 Call", "Telephone"}


def collision_time(epoch_ms: pd.Series) -> pd.Series:
    """Convert a Series of UTC epoch milliseconds to Berkeley wall-clock times.

    Parameters
    ----------
    epoch_ms : pandas.Series
        Collision timestamps as milliseconds since 1970-01-01 UTC. Values may
        be numbers or numeric strings.

    Returns
    -------
    pandas.Series
        Timezone-naive datetimes in Berkeley local time, with the original
        index. Missing or non-numeric values become NaT.
    """
    # Non-numeric entries become NaN, then NaT after conversion
    values = pd.to_numeric(epoch_ms, errors="coerce")
    # Read as UTC, shift to Berkeley time, then drop the timezone label
    return pd.to_datetime(values, unit="ms", utc=True).dt.tz_convert(LOCAL_ZONE).dt.tz_localize(None)


def collision_csv_time(timestamps: pd.Series) -> pd.Series:
    """Convert collision CSV DateTime strings from UTC to Berkeley local time.

    Parameters
    ----------
    timestamps : pandas.Series
        UTC strings in MM/DD/YYYY h:mm:ss AM/PM format.

    Returns
    -------
    pandas.Series
        Timezone-naive local datetimes with the original index. Missing or
        invalid strings become NaT.
    """
    utc = pd.to_datetime(
        timestamps, format="%m/%d/%Y %I:%M:%S %p", utc=True, errors="coerce"
    )
    return utc.dt.tz_convert(LOCAL_ZONE).dt.tz_localize(None)


def stop_time(dates: pd.Series, times: pd.Series) -> pd.Series:
    """Combine aligned MM/DD/YYYY and HH:MM string Series from Stop Data.

    Parameters
    ----------
    dates : pandas.Series of str
        Stop dates in MM/DD/YYYY format.
    times : pandas.Series of str
        Stop times in 24-hour HH:MM format, aligned with ``dates``.

    Returns
    -------
    pandas.Series
        Berkeley wall-clock datetimes. Invalid or missing entries become NaT.
    """
    # Stop Data is already recorded in local time, so no timezone shift is needed
    return pd.to_datetime(dates + " " + times, format="%m/%d/%Y %H:%M", errors="coerce")


def call_time(timestamps: pd.Series) -> pd.Series:
    """Convert an offset-bearing CreateDatetime string Series to Berkeley time.

    Parameters
    ----------
    timestamps : pandas.Series of str
        ISO 8601 timestamps that end in a UTC offset such as ``-07:00`` or ``Z``.

    Returns
    -------
    pandas.Series
        Timezone-naive datetimes in Berkeley local time. Values without an
        offset, missing values, and invalid values become NaT.
    """
    # Only trust rows whose timestamp ends with an explicit UTC offset
    offset_rows = timestamps.str.contains(r"(?:Z|[+-]\d{2}:?\d{2})$", na=False)
    # Parse those rows to UTC; all other rows become NaT
    parsed = pd.to_datetime(timestamps.where(offset_rows), format="ISO8601", utc=True, errors="coerce")
    # Shift to Berkeley time and drop the timezone label
    return parsed.dt.tz_convert(LOCAL_ZONE).dt.tz_localize(None)


def traffic_stops(stops: pd.DataFrame) -> pd.DataFrame:
    """Filter a Stop Data frame with a parsed local_time column.

    Parameters
    ----------
    stops : pandas.DataFrame
        Stop Data rows with ``City``, ``TypeOfStopDesc``,
        ``TrafficViolationType``, ``LEA_Record_ID``, and ``local_time`` columns.

    Returns
    -------
    pandas.DataFrame
        Timed Berkeley vehicle or bicycle stops with a traffic violation,
        one row per stop ID.

    Raises
    ------
    ValueError
        If an eligible stop ID has more than one distinct local time.
    """
    # Keep Berkeley vehicle or bicycle stops that have a traffic violation,
    # a stop ID, and a valid time
    eligible = stops.loc[
        stops["City"].eq("BERKELEY")
        & stops["TypeOfStopDesc"].isin(["Vehicular Stop", "Bicycle Stop"])
        & stops["TrafficViolationType"].fillna("").str.strip().ne("")
        & stops["LEA_Record_ID"].fillna("").str.strip().ne("")
        & stops["local_time"].notna()
    ]
    # Person rows from the same stop must share one time before deduplication
    if eligible.groupby("LEA_Record_ID")["local_time"].nunique().gt(1).any():
        raise ValueError("A stop ID has conflicting local timestamps")
    # Count each stop once
    return eligible.drop_duplicates("LEA_Record_ID")


def traffic_calls(calls: pd.DataFrame) -> pd.DataFrame:
    """Filter a Calls for Service frame with a parsed local_time column.

    Parameters
    ----------
    calls : pandas.DataFrame
        Calls for Service rows with ``City``, ``Call Type``, ``Source``, and
        ``local_time`` columns.

    Returns
    -------
    pandas.DataFrame
        Timed Berkeley Traffic Hazard and Reckless Vehicle records whose
        source is 911 Call or Telephone.
    """
    # Keep Berkeley traffic call types reported by phone with a valid time
    return calls.loc[
        calls["City"].eq("BERKELEY")
        & calls["Call Type"].isin(CALL_TYPES)
        & calls["Source"].isin(PHONE_SOURCES)
        & calls["local_time"].notna()
    ]


def common_dates(first: pd.Series, second: pd.Series) -> tuple[pd.Timestamp, pd.Timestamp]:
    """Find the inclusive date overlap of two local datetime Series.

    Parameters
    ----------
    first : pandas.Series of datetime
        Local times from the first dataset.
    second : pandas.Series of datetime
        Local times from the second dataset.

    Returns
    -------
    tuple of (pandas.Timestamp, pandas.Timestamp)
        The first and last shared dates, as midnight Timestamps.

    Raises
    ------
    ValueError
        If either Series has no valid times or the date ranges do not overlap.
    """
    # Both inputs need at least one valid time
    if not first.notna().any() or not second.notna().any():
        raise ValueError("No shared date range")
    # The overlap starts at the later first date and ends at the earlier last date
    start = max(first.min().normalize(), second.min().normalize())
    end = min(first.max().normalize(), second.max().normalize())
    if start > end:
        raise ValueError("No shared date range")
    return start, end


def hourly_profile(times: pd.Series) -> pd.DataFrame:
    """Summarize a local datetime Series into 24 rows, one per hour.

    Parameters
    ----------
    times : pandas.Series of datetime
        Local event times. Missing values are ignored.

    Returns
    -------
    pandas.DataFrame
        Columns ``hour`` (int, 0 to 23), ``count`` (int), and ``share``
        (float, the count divided by all valid records). Hours with no
        records have a count of 0.

    Raises
    ------
    ValueError
        If there are no valid times.
    """
    # Count records in each hour and fill empty hours with 0
    counts = times.dt.hour.value_counts().reindex(range(24), fill_value=0)
    if not counts.sum():
        raise ValueError("No valid hours to summarize")
    # Convert counts to each hour's share of all valid records
    return pd.DataFrame({"hour": range(24), "count": counts.to_numpy(),
                         "share": counts.to_numpy() / counts.sum()})


def _plot_timing_panel(ax, hourly, peaks, palette, highlight_peaks):
    """Draw an hourly profile for one day group.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        Axes to draw on.
    hourly, peaks : pandas.DataFrame
        Hourly observations and peak summaries for this group.
    palette : dict of str to str
        Plot colors by series name.
    highlight_peaks : bool
        Whether to mark all hours tied for the maximum count.

    Returns
    -------
    None
        Draws on the provided axes.
    """
    for label, line in hourly.groupby("series", sort=False):
        stats = peaks.loc[peaks.series.eq(label)].iloc[0]
        ax.plot(
            line.hour, line.share, color=palette[label], linewidth=2, marker="o", markersize=3,
            label=f"{label} · n={stats.n:,} · peak {stats.peak_hours}",
        )
        if highlight_peaks:
            peak = line.loc[line["count"].eq(line["count"].max())]
            ax.scatter(peak.hour, peak.share, color=palette[label], s=42, zorder=3)
    ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    ax.xaxis.grid(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.20), frameon=False)


def plot_timing(hourly, peaks, panels, title, path, palette, *, highlight_peaks=False):
    """Plot and save hourly shares with sample sizes and peak hours.

    Parameters
    ----------
    hourly, peaks : pandas.DataFrame
        Hourly profiles and peak summaries for a single research question.
    panels : sequence of str
        Day-group labels in plotting order.
    title : str
        Figure title, shown above the shared date window.
    path : str or pathlib.Path
        Output image path.
    palette : dict of str to str
        Plot colors by series name.
    highlight_peaks : bool, optional
        Whether to mark peak hours. Defaults to False.

    Returns
    -------
    None
        Saves the figure and displays it inline.
    """
    hourly = hourly.loc[hourly.panel.isin(panels)]
    peaks = peaks.loc[peaks.panel.isin(panels)]
    fig, axes = plt.subplots(
        1, len(panels), figsize=(12 if len(panels) == 2 else 8, 4.6),
        sharey=True, squeeze=False, layout="constrained",
    )
    first = peaks.iloc[0]
    fig.suptitle(f"{title}\n{first.start_date} to {first.end_date}", fontsize=14)
    for ax, panel in zip(axes[0], panels):
        _plot_timing_panel(
            ax, hourly.loc[hourly.panel.eq(panel)], peaks.loc[peaks.panel.eq(panel)],
            palette, highlight_peaks,
        )
        ax.set_title(panel, loc="left", fontsize=11)
        ax.set(xlim=(0, 23), ylim=(0, hourly.share.max() * 1.12),
               xticks=[0, 3, 6, 9, 12, 15, 18, 21, 23], xlabel="Berkeley local hour")
    axes[0, 0].set_ylabel("Share of records (%)")
    fig.savefig(path, bbox_inches="tight")
    plt.show()
