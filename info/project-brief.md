# Project brief: Calgary Traffic Incidents pipeline

## About
New CS grad in Calgary job hunting for entry-level data roles: analytics engineering, data engineering and GIS/spatial. No strong preference between them. Strong CS fundamentals; new to real-world data work (APIs, pipelines, dbt, spatial data). Learning by building one project.

## Goal
One public portfolio project that shows skills from all three roles: a scheduled pipeline that pulls Calgary's Traffic Incidents open data, cleans and tests it with dbt, joins it to community boundaries, and publishes a map that answers a real question.

Candidate question (to refine; it should be the user's own): Which Calgary communities and times of day see the most traffic disruptions, and how has that changed since 2016?

## Why this project
- Covers the skills in most entry-level postings: SQL, Python, dbt with tests, dimensional modeling, a scheduled pipeline, Git/CI, spatial basics (CRS, spatial joins, H3) and communicating findings.
- Real, messy data with documented quirks that make good interview stories.
- Local and relevant to Calgary employers. About 66,000 rows, small enough to finish.
- Ends in a live link, not a screenshot.
- One repo, framed three ways (data engineering, analytics engineering, GIS) in resume bullets and the README.

## Proposed stack (not all confirmed)
- Ingestion: Python with requests (the user chose this over sodapy). Raw JSON saved untouched.
- Warehouse: DuckDB with the spatial extension, or Postgres + PostGIS. Not decided.
- Transformation: dbt Core. Scheduling: GitHub Actions. Output: MapLibre, Kepler.gl or Evidence.
- Deliberately avoiding Spark, Kafka and Terraform unless there is a real reason.

## Plan and status
1. Explore the data: DONE. Findings are in data-findings.md.
2. Pipeline: IN PROGRESS. Move fetch and fetch_all out of the notebook into a script (src/traffic_incidents/ingest.py) with a main() that pulls everything and saves raw JSON under data/raw/ (gitignored). Later: a refresh/sync strategy and scheduling.
3. dbt models: staging (cast types, own key, dedupe rules), a fact table, tests and docs.
4. Spatial: fetch the community boundaries layer (check which layer and its CRS), spatial join, H3 aggregation, map.
5. Polish: README with architecture diagram, decisions and why, and data quality findings; CI passing; live link.

## Decisions made
- requests instead of sodapy.
- Save the raw API response untouched with json.dump; load with json.load, then build the DataFrame. Reason: pd.read_json silently turned '1.0' into 1 and hid a difference in the data.
- Page requests ordered by start_dt_utc, id (start_dt_utc alone has ties).
- The notebook refreshes via a manual toggle for now. A row-count check alone cannot detect edits, or equal numbers of adds and deletes.
- Geography will come from coordinates (spatial join to boundaries), not the quadrant column, which is null for most of 2019-2021.
- Dropped the quadrant-vs-incident_info comparison as low value.

## Open decisions
- Grain of the fact table, and the rule for grouping near-duplicate rows into one incident.
- Refresh strategy: full re-pull (about 66,000 rows, roughly 5 minutes) vs incremental. Whether modified_dt_utc can serve as a watermark (it has nulls, and it is untested whether old incidents ever change).
- Warehouse choice.
- Time zone handling (the data is UTC; analysis should use America/Edmonton).
- Which community boundary layer to use, and its coordinate system.

## Environment
- Windows, VS Code notebooks, Python virtual environment in the project folder. Repo name: Traffic Incidents (src/traffic_incidents/...).
- No Socrata app token (the verification email never arrived), so requests are throttled.

## Files
- data-findings.md: what we learned about the data
- data_query.ipynb: exploration notebook
- ingest.py: the ingestion script, once it exists
