# Calgary Traffic Incidents: data findings
Source: data.calgary.ca dataset 35ra-9556 (Socrata API). Snapshot pulled 2026-12-09.

## Size and freshness
- 66,536 rows at pull time. The count grew by 31 rows between Dec 7 and Dec 9 (66,505 to 66,536).
- start_dt_utc runs from 2016-12-06 to a few hours before the pull.
- Rows per year: 4,629 to 7,575 for full years 2017-2025; 7,696 for 2026 (to Dec 9); 311 for 2016 (from Dec 6). 2019 is the lowest (4,629), not investigated.

## Access
- A default request returns 1,000 rows. Paged with $limit/$offset, ordered by start_dt_utc, id (start_dt_utc alone has ties; id breaks them). A page size of 10,000 works.
- Full pull takes about 5 minutes without an app token (the token email never arrived). Rows pulled matched the server count (checked at 66,505 and 66,535).
- A count-only sync check cannot detect edits, or equal numbers of adds and deletes.

## Types
- The API returns everything as strings except `point`. In six rows `count` is '1.0' instead of '1'. pd.read_json silently merged them, so the raw JSON is saved untouched and loaded with json.load.
- `point` coordinates appeared as strings in some displays and numbers in others (unresolved). Use the latitude/longitude columns.

## id
- Unique: 66,536 of 66,536.
- It looks like a derived key (timestamp + lat + lon), not source-assigned (inferred from its structure).
- Its format differs by era in the sample rows checked (lat/lon order differs; some use a "T" separator). A changed coordinate would change the id (inferred, not tested). Build our own key in staging.

## Nulls
- quadrant is null in 14,058 rows (21%); 14,056 of them are in 2019-2021 (2020 is entirely null). modified_dt_utc is null in the same years.
- Coordinates are present in every row, so derive geography from them (spatial join), not from quadrant.
- 31 rows from 2026-10-29/30 lack modified_dt_utc but have quadrant: a short gap, not "never edited".
- 2 rows have a null description.
- In an earlier 10,000-row sample, 53 rows had no Socrata computed-region values. Cause unresolved; those columns are not used.

## Near-duplicates
- 63,088 distinct start times across 66,536 rows: up to 3,448 rows share a start time with another row.
- The two largest groups (6 rows each, 2019-03-23 16:59 and 2026-11-11 11:23:19) describe one event with slightly different coordinates and descriptions. In the 2026 group, modified times spread over about 4 hours.
- Hypothesis (untested): each row is an update to one incident, stored as a new row because id includes the coordinates.
- Possible rule: keep the latest modified_dt_utc per incident. It does not work for 2019-2021 (no modified times).
- There is no source identifier that links rows from the same incident (id is unique per row). We need a grouping rule, such as the same start_dt_utc plus a similar location or description. Decide in dbt.

## Not pursued
- Comparing the quadrant column with the suffix in incident_info. The checks were incomplete (nulls and short substrings muddied them). We will use coordinates instead.

## Open questions
- Is 2019's lower count real?
- Do old incidents ever get modified? (Test: sort by modified_dt_utc descending and look at their start dates.)
- Timestamps are UTC (inferred from the column name and the +00:00 in id). Convert to America/Edmonton for time-of-day analysis.
