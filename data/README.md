# Data

The shared CSV snapshots come from the [Berkeley Police Transparency Hub](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/).
The table reports the earliest and latest valid local dates found in the
checked-in files. The date a file was first committed records when it entered
this repository. The original download dates were not recorded here.

| File | Berkeley PD source | Valid local dates | Rows with valid dates / total | First committed | Record unit and use |
|---|---|---|---:|---|---|
| `stopData2020.csv` | [Stop Data, Oct 2020–Dec 2023 catalog item](https://www.arcgis.com/home/item.html?id=35cc0ccb17ba400b93cba5db5a37b140) | 2020-10-01 to 2024-03-02 | 18,090 / 18,090 | 2026-11-25 | One person per row. Used in Question 01 and the Question 06 street analysis. |
| `stopData2024.csv` | [Stop Data, 2024–Current catalog item](https://www.arcgis.com/home/item.html?id=078f7d987228453ca30cf7a99311d8de) | 2024-01-01 to 2026-05-26 | 10,931 / 10,931 | 2026-11-25 | One person per row. Used in Questions 01, 03, and 05 and the Question 06 grid check. |
| `useOfForce.csv` | [Use of Force portal](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/use-of-force) | 2021-01-02 to 2026-11-22 | 9,934 / 9,934 | 2026-11-25 | A source use-of-force record. Incident and subject identifiers may repeat. Used in Question 02. |
| `callsForService2021_2026.csv` | [Calls for Service portal](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/cfs-stats) | 2021-01-01 to 2026-09-25 | 351,122 / 351,184 | 2026-12-01 | A source call record. Used in Questions 04 and 06. |
| `collisions2011_2026.csv` | [Collision Data catalog item](https://www.arcgis.com/home/item.html?id=fcb1720b81844fed9d2212ffe2f35c74) | 2007-12-03 to 2026-11-01 | 16,536 / 16,639 | 2026-12-01 | A recorded collision. Used in Questions 03, 04, and 06. |

The catalog titles and local date coverage can differ. The dates above are
observed minima and maxima in the CSVs. See each notebook for its analysis
window and exclusions.

**Counting stops.** Question 01 pools the two exports after keeping one row per
stop ID within each file. Question 03 counts one eligible Berkeley traffic stop per
stop ID. Question 05 analyzes eligible person-level records, so a stop with
multiple people can contribute more than one row. The two denominators reflect
different questions.

## Columns we use

**Stop Data**

| Column | Meaning |
|---|---|
| `StopDate`, `StopTime` (2024 file) / `DateTimeOfStop` (2020 file) | When the stop happened (local time) |
| `LEA_RecordID` (2020) / `LEA_Record_ID` (2024) | Stop ID used to combine person rows within a file |
| `DurationOfStop` (2020) / `StopDuration` (2024) | Recorded stop duration in minutes |
| `RespToServiceCall` (2020) / `CallForService` (2024) | Call-for-service status. Uses Yes/No or Y/N, depending on the file. |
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
| `Date`, `Time` | Local date and time of the collision. Questions 03 and 04 convert the UTC `DateTime` field and verify the result against `Hour`. |
| `Accident Location` | Intersection, e.g. "Ashby Avenue & Shattuck Avenue" |
| `x`, `y` | Location in Web Mercator metres (converted to lat/long with `src/locations.py`) |
| `Injury Severity` | No injury, minor, serious, fatal, ... |

**Use of Force**

| Column | Meaning |
|---|---|
| `Subject_Incident Number` | Identifier for a subject within an incident. Question 02 keeps one row per identifier. |
| `Sex`, `Race` | Recorded demographic fields used in the comparison |
| `OccurredDate` | Recorded date of the incident, used to describe file coverage |
