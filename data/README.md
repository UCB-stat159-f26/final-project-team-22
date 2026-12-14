---
pagetitle: Data Inventory
---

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

Types below describe how the analyses interpret the CSV fields. Empty CSV
fields are read as missing. Labels such as Unknown are recorded categories,
and each analysis applies its documented exclusions. Identifiers are labels
and are not used as numerical measurements.

### Stop Data

| Column | Meaning | Analysis type | Encoding and missing values |
|---|---|---|---|
| `StopDate`, `StopTime` (2024) / `DateTimeOfStop` (2020) | Recorded stop date and time | Local datetime | StopDate and StopTime use MM/DD/YYYY and HH:MM. Exclude unparseable times from time-window comparisons. |
| `LEA_RecordID` (2020) / `LEA_Record_ID` (2024) | Identifier for a stop within an export | String | Person records can share a Stop ID. Q01, Q03, and Q06 count unique stops within a file. |
| `DurationOfStop` (2020) / `StopDuration` (2024) | Recorded duration in minutes | Integer | Q01 converts these fields to whole minutes and checks for invalid entries. |
| `RespToServiceCall` (2020) / `CallForService` (2024) | Whether a stop responded to a call for service | Boolean after recoding | Yes/No in the older export and Y/N in the newer export. |
| `City` | Recorded city of the stop | String | Labels can vary in case and whitespace. Q03 and Q06 use the recorded city to select Berkeley stops. |
| `TrafficViolationType` | Recorded traffic-violation category | Categorical | Moving violation, Equipment violation, or Non-moving violation including registration. A blank supplies no traffic-violation category. |
| `ResultOfStop` (2024) | Recorded outcome or outcomes for a person | Delimited text | Multiple outcomes use a vertical bar separator. Q05 groups them by severity as Arrest, Citation, Warning, or No action / other. |
| `TypeOfStop` (2020) / `TypeOfStopDesc` (2024) | Recorded stop type | Categorical | Vehicle, Pedestrian, and Bicycle in the older export correspond to Vehicular Stop, Pedestrian Stop, and Bicycle Stop in the newer export. |
| `LocationDescription` (2020) | Recorded block or street text | String | Q06 extracts and normalizes street names for the street comparison. |
| `Latitude`, `Longitude` (2024) | Recorded stop coordinates in degrees | Numeric | 87 rows have blank coordinates in this snapshot. Q06 requires coordinates within the grid bounds. |

### Calls for Service

| Column | Meaning | Analysis type | Encoding and missing values |
|---|---|---|---|
| `Incident_Number` | Call incident identifier | String | Q04 checks the number of distinct IDs among retained calls. |
| `CreateDatetime` | When the call was created | Datetime with UTC offset | Convert valid timestamps to Berkeley time. The snapshot contains 62 blanks. |
| `City` | Recorded city of the call | String | Q04 and Q06 retain Berkeley calls. |
| `Call_Type` | Call code and label | Categorical | For example, CFS 23103 - Reckless Vehicle. Q04 selects two labels and Q06 uses 12 traffic-related codes. |
| `Source` | Recorded source of the call | Categorical | Q04 includes only 911 Call and Telephone. Blank or other sources do not qualify for Q04. |
| `Block_Address` | Recorded block or intersection | String | Q06 extracts street names from this text. |

### Collisions

| Column | Meaning | Analysis type | Encoding and missing values |
|---|---|---|---|
| `Date`, `Time` | Recorded local collision date and time | Local datetime | Q06 combines these fields for date filtering. Q03 and Q04 use them for source checks. |
| `DateTime` | Recorded collision timestamp in UTC | Datetime | The CSV stores month/day/year and 12-hour time with AM/PM. Q03 and Q04 convert to Berkeley time. The field has 103 blanks. |
| `Hour` | Recorded local clock hour | Nullable integer | Values 0–23. Q03 and Q04 use nonmissing values to check the converted hour. |
| `Accident Location` | Recorded intersection or location | String | Q06 extracts street names from this text. |
| `x`, `y` | Location in Web Mercator meters | Numeric | Q06 converts these coordinates to latitude and longitude for its grid. |
| `Injury Severity` | Recorded level of injury | Categorical | Source labels include no injury, minor, serious, and fatal. |

### Use of Force

| Column | Meaning | Analysis type | Encoding and missing values |
|---|---|---|---|
| `Incident Number` | Identifier for the incident | String | Multiple subjects can share an incident number. |
| `Subject_Incident Number` | Identifier for a subject within an incident | String | Q02 excludes missing IDs and deduplicates on this field together with the incident number because subject identifiers can recur across incidents. |
| `Sex` | Recorded sex of the subject | Categorical | The file contains Female, Male, Non-Binary, Unknown, and blank values. Q02 compares Female and Male records. |
| `Race` | Recorded race of the subject | Categorical | Q02 excludes blank and Unknown entries and retains the documented racial categories. |
| `OccurredDate` | Recorded incident date used to describe file coverage | Date | The data inventory uses observed valid dates in this snapshot. |
