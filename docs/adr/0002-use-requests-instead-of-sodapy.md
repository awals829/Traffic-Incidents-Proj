# 2. Use requests instead of sodapy

Date: 2026-12-10

## Status

Accepted

## Context

The source data is served by a Socrata (SODA) API. sodapy, the Python client
for it, is no longer maintained. The API itself is plain HTTPS with query
parameters, so a dedicated client adds little.

## Decision

We will call the API directly with `requests` and remove sodapy as a dependency.

## Consequences

- One fewer dependency, and no reliance on an unmaintained package.
- Paging and query parameters are built by hand, so the request logic is
  visible and testable.
- Any future API changes must be handled in our own code rather than by a client library.

---

<br>

Back to main table [ADR Table](0000_ADR_TABLE.md)