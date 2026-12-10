# ADR-010: Edge apps run as Docker containers on EdgeLink

- **Status:** Accepted
- **Date:** 26 Feb 2023
- **Author:** Manish Joshi
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Native binaries made updates fragile.

## Decision
Edge workloads are packaged as signed OCI containers.

## Consequences
Requires 2 GB RAM minimum; EL-200 limited to 2 containers.
