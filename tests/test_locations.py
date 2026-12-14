"""Unit tests for src/locations.py (Question 06)."""

import numpy as np
import pytest

from src.locations import count_by_street, extract_streets, normalize_street, webmercator_to_latlon


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("2100 block of Shattuck Ave", "SHATTUCK"),
        ("SHATTUCK AVE", "SHATTUCK"),
        ("Shattuck Avenue", "SHATTUCK"),
        ("1300 ASHBY AVE", "ASHBY"),
        ("2000 block of 10th", "10TH"),
        ("10th St", "10TH"),
        ("MLK Jr Way", "MARTIN LUTHER KING JR"),
        ("2100 MARTIN LUTHER KING JR WAY", "MARTIN LUTHER KING JR"),
        ("Martin Luther King Jr Way", "MARTIN LUTHER KING JR"),
        ("SAN PABLO AVE", "SAN PABLO"),
        ("Allston Way", "ALLSTON"),
        ("", None),
        (None, None),
        (np.nan, None),
    ],
)
def test_normalize_street(raw, expected):
    """Check that block numbers, suffixes, case, and MLK aliases reduce to one canonical name, and empty input gives None."""
    assert normalize_street(raw) == expected


def test_extract_streets_formats():
    """Check intersections joined by "&", "and", or "/", block addresses, duplicate streets, and None."""
    assert extract_streets("SAN PABLO AVE  &  CEDAR ST") == ["SAN PABLO", "CEDAR"]
    assert extract_streets("Shattuck and Allston") == ["SHATTUCK", "ALLSTON"]
    assert extract_streets("62nd & Adeline Street") == ["62ND", "ADELINE"]
    assert extract_streets("900 block of Allston Way") == ["ALLSTON"]
    assert extract_streets("Ashby Ave / Ashby Ave") == ["ASHBY"]
    assert extract_streets(None) == []


def test_count_by_street_counts_intersections_for_both_streets():
    """Check that an intersection event is counted once for each street it touches."""
    counts = count_by_street(["ASHBY AVE & COLLEGE AVE", "1300 ASHBY AVE", "College Avenue"])
    assert counts["ASHBY"] == 2
    assert counts["COLLEGE"] == 2
    assert counts.index[0] in {"ASHBY", "COLLEGE"}


def test_webmercator_to_latlon_known_point():
    """Check a known Berkeley collision point converts to the expected latitude and longitude."""
    # Point from the collision data near Adeline St & Harmon St, Berkeley
    lat, lon = webmercator_to_latlon([-13611162.156479014], [4558214.009118099])
    assert lat[0] == pytest.approx(37.849, abs=0.002)
    assert lon[0] == pytest.approx(-122.271, abs=0.002)


def test_webmercator_origin():
    """Check that the Web Mercator origin (0, 0) maps to latitude 0 and longitude 0."""
    lat, lon = webmercator_to_latlon([0.0], [0.0])
    assert lat[0] == pytest.approx(0.0)
    assert lon[0] == pytest.approx(0.0)


@pytest.mark.parametrize(("raw", "expected"), [
    ("The Circle", "THE CIRCLE"),
    ("W Frontage Rd", "WEST FRONTAGE"),
    ("Eastshore Hwy", "EASTSHORE HIGHWAY"),
])
def test_berkeley_street_aliases_and_proper_name(raw, expected):
    """Preserve The Circle and combine spelling variants of the same street."""
    assert normalize_street(raw) == expected
