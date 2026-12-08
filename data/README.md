# Data

All raw data come from the [Berkeley Police Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/) (Open Data Portal) and are stored here unchanged.

| File | Dataset | Time covered | Rows | Location info | Used by |
|---|---|---|---|---|---|
| `stopData2020.csv` | Stop Data (RIPA) | Oct 2020 to Mar 2024 | 18,090 | Street address + lat/long | Q2 street analysis |
| `stopData2024.csv` | Stop Data (RIPA) | Jan 2024 to May 2026 | 10,931 | Lat/long only | Q1; Q2 map check |
| `useOfForce.csv` | Use of Force | see file | 9,934 | Block address | Charles's analysis |
| `callsForService2021_2026.csv` | Calls for Service | Jan 2021 to Sep 2026 | 351,184 | Street address only | Q2 |
| `collisions2011_2026.csv` | Collision Data (Traffic Safety) | 2011 to 2026 | 16,639 | Intersection name + map x/y | Q2 |

Each row of the stop data is one **person** stopped (a stop with two people has two rows).

## Columns we use

**Stop Data**

| Column | Meaning |
|---|---|
| `StopDate`, `StopTime` (2024 file) / `DateTimeOfStop` (2020 file) | When the stop happened (local time) |
| `TrafficViolationType` | Filled in only for traffic-violation stops: Moving, Equipment, or Non-moving violation |
| `ResultOfStop` | What happened (warning, citation, arrest, ...); several results are separated by `\|` |
| `TypeOfStopDesc` | Vehicle, pedestrian or bicycle stop |
| `LocationDescription` (2020 file) | Text address, e.g. "2100 block of Allston Way" |
| `Latitude`, `Longitude` | Stop location |

**Calls for Service**

| Column | Meaning |
|---|---|
| `CreateDatetime` | When the call was created (with UTC offset) |
| `Call_Type` | Call code and name, e.g. "CFS 23103 - Reckless Vehicle" |
| `Block_Address` | Block or intersection, e.g. "2600 DURANT AVE" or "SAN PABLO AVE & CEDAR ST" |

**Collisions**

| Column | Meaning |
|---|---|
| `Date`, `Time` | Local date and time of the collision (`DateTime` is in UTC, so we do not use it) |
| `Accident Location` | Intersection, e.g. "Ashby Avenue & Shattuck Avenue" |
| `x`, `y` | Location in Web Mercator metres (converted to lat/long with `src/locations.py`) |
| `Injury Severity` | No injury, minor, serious, fatal, ... |
