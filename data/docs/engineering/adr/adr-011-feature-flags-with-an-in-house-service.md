# ADR-011: Feature flags with an in-house service

- **Status:** Accepted
- **Date:** 05 Jul 2023
- **Author:** Amit Chandran
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Third-party flag service pricing scaled poorly.

## Decision
Build 'Toggle' on top of PostgreSQL and Redis.

## Consequences
Low cost; we own maintenance.
