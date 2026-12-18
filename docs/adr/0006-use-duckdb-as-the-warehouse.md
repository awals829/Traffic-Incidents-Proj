# 6. Use DuckDB as the warehouse

Date: 2026-12-15

## Status

Accepted

## Context

The transformation layer (dbt) needs a database to build models in. The workload
is analytical: scans and aggregations over a single incident table, with one user.
Options considered: DuckDB, PostgreSQL (with PostGIS for spatial work).

## Decision

We will use DuckDB through the `dbt-duckdb` adapter.

## Consequences

- No server to install or run; the database is a single local file.
- Its columnar engine suits analytical queries.
- Most SQL written here carries over to PostgreSQL or a cloud warehouse.
- It is not a multi-user server, so it cannot directly back a live web application.
- If spatial work outgrows it, PostgreSQL + PostGIS is the planned path; revisit
  this when spatial joins begin.

---

<br>

Back to main table [ADR Table](0000_ADR_TABLE.md)
