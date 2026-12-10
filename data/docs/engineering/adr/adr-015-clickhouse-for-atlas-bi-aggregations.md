# ADR-015: ClickHouse for Atlas BI aggregations

- **Status:** Accepted
- **Date:** 09 May 2022
- **Author:** Sachin Abraham
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Dashboard queries over raw data were slow.

## Decision
Materialise rollups into ClickHouse for Atlas BI.

## Consequences
Sub-second dashboards; data duplicated.
