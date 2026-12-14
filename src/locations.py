"""Helper functions for matching Berkeley locations across datasets.

Calls for Service only has text addresses (no coordinates), so we compare
datasets at the street level. Used by notebooks/06_where_collisions_calls_stops.ipynb.
"""

import re

import numpy as np
import pandas as pd

_SUFFIXES = {
    "AVENUE", "AVE", "AV", "STREET", "ST", "ROAD", "RD", "BOULEVARD", "BLVD",
    "PLACE", "PL", "DRIVE", "DR", "LANE", "LN", "COURT", "CT", "TERRACE", "TER",
    "CIRCLE", "CIR", "PARKWAY", "PKWY", "WAY", "PATH", "SQUARE", "SQ", "ALLEY",
}

_ALIASES = {
    "W FRONTAGE": "WEST FRONTAGE",
    "EASTSHORE HWY": "EASTSHORE HIGHWAY",
    "MLK JR": "MARTIN LUTHER KING JR",
    "MLK": "MARTIN LUTHER KING JR",
    "MARTIN LUTHER KING": "MARTIN LUTHER KING JR",
    "M L KING JR": "MARTIN LUTHER KING JR",
}


def normalize_street(name):
    """Reduce one street name to a canonical base name.

    Removes house or block numbers ("2100", "2100 block of"), the street
    suffix ("Ave", "Street", "Way", ...), punctuation and extra spaces, and
    uppercases the result. For example "2100 block of Shattuck Ave",
    "SHATTUCK AVE" and "Shattuck Avenue" all become "SHATTUCK".

    Parameters
    ----------
    name : str or None
        A single street name, possibly with a house or block number.

    Returns
    -------
    str or None
        The canonical street name, or None if nothing usable is left.
    """
    if name is None or (isinstance(name, float) and np.isnan(name)):
        return None
    s = str(name).upper()
    s = re.sub(r"[.,#]", " ", s)
    s = re.sub(r"^\s*\d+\s+(BLOCK\s+(OF\s+)?)?", "", s)  # leading house/block number
    s = re.sub(r"^\s*BLOCK\s+(OF\s+)?", "", s)
    words = s.split()
    # Strip suffixes so abbreviated and full street names can match.
    while len(words) > 1 and words != ["THE", "CIRCLE"] and words[-1] in _SUFFIXES:
        words = words[:-1]
    s = " ".join(words).strip()
    # Map agency-specific spellings to the same street before counting.
    s = _ALIASES.get(s, s)
    return s or None


def extract_streets(location):
    """Split a location string into the canonical streets it mentions.

    Handles single addresses ("1300 ASHBY AVE", "2100 block of Milvia St")
    and intersections joined by "&", "/" or " and "
    ("SAN PABLO AVE & CEDAR ST", "Shattuck and Allston").

    Parameters
    ----------
    location : str or None
        Raw location text from any of the three datasets.

    Returns
    -------
    list of str
        Unique canonical street names in the order they appear (empty list
        if none).
    """
    if location is None or (isinstance(location, float) and np.isnan(location)):
        return []
    parts = re.split(r"\s*&\s*|\s*/\s*|\s+AND\s+", str(location).upper())
    streets = []
    for p in parts:
        s = normalize_street(p)
        if s and s not in streets:
            streets.append(s)
    return streets


def count_by_street(locations):
    """Count events per street.

    An event at an intersection counts once for each street it touches, so
    totals can exceed the number of events.

    Parameters
    ----------
    locations : iterable of str
        Raw location strings, one per event.

    Returns
    -------
    pandas.Series of int
        Event counts indexed by canonical street name, sorted descending.
    """
    counts = {}
    for loc in locations:
        # Each distinct street at an intersection receives one event count.
        for s in extract_streets(loc):
            counts[s] = counts.get(s, 0) + 1
    return pd.Series(counts, dtype="int64").sort_values(ascending=False)


def webmercator_to_latlon(x, y):
    """Convert Web Mercator (EPSG:3857) metres to latitude/longitude degrees.

    The collision data stores locations as Web Mercator x/y.

    Parameters
    ----------
    x, y : array-like of float
        Easting and northing in metres.

    Returns
    -------
    tuple of numpy.ndarray
        ``(lat, lon)`` in decimal degrees (WGS84).
    """
    r = 6378137.0
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    lon = np.degrees(x / r)
    lat = np.degrees(2 * np.arctan(np.exp(y / r)) - np.pi / 2)
    return lat, lon
