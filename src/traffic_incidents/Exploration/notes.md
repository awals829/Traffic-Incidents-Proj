# Calgary Traffic Incidents: data findings

Source: data.calgary.ca dataset 35ra-9556 (Socrata API). Snapshot date pulled 2026-12-09.

## Size and time table

- 66,536 rows at pull time; This changes as the database is updated and pulled into the notebook.
- start_dt_utc runs from 2016-12-06 to hours before the pull. Roughly 5,000-7,700 rows per year (2016 and 2026 are partial). 2019 is lower (4,629), not investigated.

## Access

- A default request returns 1,000 rows. Paged with limit/offset, ordered by start_dt_utc, id (start_dt_utc alone has ties).
- Full pull takes about 5 minutes without an app token (token email never arrived). Rows pulled matched the server count.

## Types

- The API returns everything as strings except `point`. In six rows `count` is '1.0' instead of '1'. pd.read_json silently merged them, so the raw JSON is saved untouched.
- `point` coordinates appeared as strings in some displays and numbers in others (unresolved). Use the latitude/longitude columns.

## id

- Unique: 66,536 of 66,536. It's a derived key (timestamp + lat + lon), not source-assigned (inferred).
- A similar entry, at the same time, with a new coordinate results in a new id.

## Nulls

- quadrant is null in 14,058 rows (21%); 14,056 are in 2019-2021 (2020 is entirely null). modified_dt_utc is null in the same years.
- Coordinates are present in every row, so I'll derive geography from them (spatial join), not from quadrant.
- 31 rows from 2026-10-29/30 lack modified_dt_utc but have quadrant: a short gap, not "never edited".
- 2 rows have null description.

## Near-duplicates

- 63,088 distinct start times across 66,536 rows: up to 3,448 rows share a start time with another.
- The two largest groups (6 rows each, 2019-03-23 16:59 and 2026-11-11 11:23:19) describe one event with slightly different coordinates and descriptions. In the 2026 group, modified times spread over about 4 hours.
- Hypothesis (untested): it's possible each row is an update to one incident, stored as a new row because id includes the coordinates (which vary through precision) therefore creating a new unique row.
- Possible rule: keep the latest modified_dt_utc per incident. It doesn't work for 2019-2021 (no modified times). Decide in dbt.
- There's no source identifier that links rows from the same incident (id is unique per row). We'd need a grouping rule, such as the same start_dt_utc plus a similar location or description. Decide in dbt.
