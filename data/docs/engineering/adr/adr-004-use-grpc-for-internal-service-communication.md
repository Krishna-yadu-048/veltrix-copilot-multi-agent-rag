# ADR-004: Use gRPC for internal service communication

- **Status:** Accepted
- **Date:** 29 Nov 2021
- **Author:** Fathima Singh
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
JSON over HTTP added latency and lacked schemas.

## Decision
Use gRPC with Protobuf schemas in a shared repo.

## Consequences
Strong typing; browser clients still use REST.
