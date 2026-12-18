# 1. Use uv for environment management

Date: 2026-12-10

## Status

Accepted

## Context

The project needs a reproducible Python environment: pinned dependency versions,
an isolated virtual environment, and a single command to recreate both.
Options considered: pip + venv, Poetry, uv.

## Decision

We will use uv to manage the virtual environment and dependencies, declared in
`pyproject.toml` and locked in `uv.lock`.

## Consequences

- One tool replaces pip, venv and a separate lock tool; installs are fast.
- `uv.lock` pins exact versions, so the environment can be rebuilt identically.
- Contributors need uv installed. `pyproject.toml` is a standard format, so moving
  to another tool later is possible.

---

<br>

Back to main table [ADR Table](0000_ADR_TABLE.md)
