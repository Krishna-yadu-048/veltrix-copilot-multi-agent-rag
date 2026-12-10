# ADR-005: Adopt OpenTelemetry for observability

- **Status:** Accepted
- **Date:** 16 Sep 2022
- **Author:** Anand Saxena
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Vendor-specific agents made migration hard.

## Decision
Instrument all services with OpenTelemetry SDKs.

## Consequences
Vendor-neutral; some extra setup.
