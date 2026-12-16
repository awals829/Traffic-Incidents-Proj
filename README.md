# Calgary Traffic Incidents Pipeline

A small learning pipeline that turns Calgary's traffic incident feed into clean, tested data you can map.

## Why this exists

This project is practice in the full path from messy public data to something useful: gathering it, cleaning it, loading it into a database, and mapping it. It is also a test of whether that process is worth the effort for city data.

## The question

***Which Calgary communities have traffic incidents most often, and where within them?***

## How it works

```
City of Calgary Open Data
|
v
ingest.py -->  data/raw/  (timestamped JSON, never overwritten)
|
v
DuckDB + dbt  (staging, cleaning, tests)
|
v
Join to community boundaries
|
v
Map
```

- **Current Testing Data Source:** [Traffic Incidents dataset](https://data.calgary.ca/Transportation-Transit/Traffic-Incidents/35ra-9556/about_data) ([Socrata API docs](https://dev.socrata.com/foundry/data.calgary.ca/35ra-9556))
- **Ingest:** Python with `requests`, managed with `uv`
- **Warehouse:** DuckDB
- **Transform and test:** dbt (`dbt-duckdb`)

## Status

| Step | What | State |
|------|------|-------|
| 1 | Explore the data | Done |
| 2 | Ingest script (traffic incidents only) | Done |
| 3 | dbt staging models and tests | In progress |
| 4 | Boundary join and map | Next |
| 5 | Tests, CI, polish | Later |

## Run it

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run python ingest.py
```

Raw files land in `data/raw/`, which is not committed to git.

## Decisions

Design decisions and the reasons behind them are recorded in [`docs/adr`](docs/adr).
A quick table of all records is in [`docs/adr/ADR_TABLE.md`](docs/adr/ADR_TABLE.md).

## Later

The longer-term idea is a single layered Calgary database where map data and table data fill gaps in each other. Today, answering a question about the city often means hunting down several datasets, each with its own format, and lining them up by hand. If they all lived in one place, already cleaned and joined by **where** and **when**, more questions could be answered with less work.

### Shared base layers

Boundary layers come first, from largest to smallest:

1. City boundary as the base layer
2. Quadrants
3. Communities

Boundaries will be pulled as a regular source on each refresh, so that changes flow through to every dataset that is joined to them. Together with a shared calendar of dates and times, they give every other dataset a common place and time to connect to.

### Possible goals

- **Fill gaps between datasets.** A record with only coordinates can gain a community and quadrant. A table with only a community name can be placed on the map.
- **Ask questions across datasets.** For example: do incidents rise during snowfall, near road construction, or in communities with more people?
- **Compare fairly.** Turn raw counts into rates, such as incidents per resident or per kilometre of road, so that large and small communities can be compared.
- **Add datasets the same way each time.** Each new source follows the pattern this pipeline sets: ingest to raw files, clean and test in dbt, then join to the shared base layers. The ingest script is built for the traffic incidents dataset for now. It will become general once a few more datasets show which parts actually change between them.

### Open questions

- Which datasets add the most value next, and how well do they line up in place and time?
- Should old records keep the boundaries that existed when they happened, or always use the current ones?
- Is the effort of keeping everything in one place worth it compared with pulling data as needed?

None of this is promised. It depends on what the first dataset shows about the value of the process.
