# 4. Keep data out of version control

Date: 2026-12-14

## Status

Accepted

## Context

Raw pulls are large, grow with every run (ADR 4), and can be regenerated from
the public API at any time. Git handles large, frequently added data files poorly.

## Decision

The `data/` directory is listed in `.gitignore`. Only code and configuration are committed.

## Consequences

- The repository stays small and its history is about code.
- A fresh clone has no data; the ingest script must be run first.
- Past snapshots exist only on the machine that pulled them, not in git history.

---

<br>

Back to main table [ADR Table](0000_ADR_TABLE.md)