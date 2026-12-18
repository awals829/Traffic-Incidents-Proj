# 3. Store raw pulls as immutable, timestamped files

Date: 2026-12-14

## Status

Accepted

## Context

Each ingest run downloads the full dataset. If a run overwrote the previous file,
a bad pull would destroy the last good copy, and there would be no way to see
how the source changed between runs.

## Decision

Each pull is written to `data/raw/` with a timestamp in its filename. Files are
opened with mode `"x"`, which raises `FileExistsError` instead of overwriting.
Raw files are never edited after they are written.

## Consequences

- Every downstream model can be rebuilt from untouched source data.
- An accidental overwrite fails loudly instead of silently losing data.
- Disk use grows with every run; a retention or cleanup policy will be needed later.

---

<br>

Back to main table [ADR Table](0000_ADR_TABLE.md)