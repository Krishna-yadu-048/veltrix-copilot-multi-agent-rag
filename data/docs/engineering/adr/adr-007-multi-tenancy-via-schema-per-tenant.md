# ADR-007: Multi-tenancy via schema-per-tenant

- **Status:** Accepted
- **Date:** 20 Sep 2023
- **Author:** Abhishek Reddy
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Row-level tenancy risked cross-tenant leakage.

## Decision
Each tenant gets its own PostgreSQL schema; large tenants get dedicated clusters.

## Consequences
Strong isolation; migrations must run per schema.
