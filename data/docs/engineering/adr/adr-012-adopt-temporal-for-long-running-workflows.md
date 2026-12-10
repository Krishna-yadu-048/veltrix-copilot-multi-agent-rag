# ADR-012: Adopt Temporal for long-running workflows

- **Status:** Accepted
- **Date:** 30 Sep 2022
- **Author:** Nandini Narayanan
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Cron jobs and ad-hoc queues were unreliable for exports.

## Decision
Use Temporal for exports, billing runs and onboarding workflows.

## Consequences
Reliable retries; new infrastructure to operate.
