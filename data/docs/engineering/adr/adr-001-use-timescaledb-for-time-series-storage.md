# ADR-001: Use TimescaleDB for time-series storage

- **Status:** Accepted
- **Date:** 14 Aug 2020
- **Author:** Sachin Abraham
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
We needed SQL compatibility and compression for high-volume telemetry.

## Decision
Adopt TimescaleDB on PostgreSQL 16 with native compression.

## Consequences
Compression ratios of ~12x; requires expertise in chunk tuning.
