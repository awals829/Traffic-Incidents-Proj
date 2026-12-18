# 5. Record architecture decisions

Date: 2026-12-15

## Status

Accepted

## Context

Several design decisions have already been made (tooling, raw data handling, warehouse choice),
and their reasoning needs to live in a documented record. Without a record, it is hard to tell later
why something was done.

## Decision

Record project decisions in a subset of the Architecture Decision Records format. Storing records in `docs/adr/` as numbered Markdown files.

## Consequences

- Each decision's reasoning is versioned alongside the code.
- Changing a decision means writing a new ADR that supersedes the old one, which keeps the history readable.
- Small overhead per decision; trivial choices should not get an ADR.

---

<br>

Back to main table [ADR Table](0000_ADR_TABLE.md)