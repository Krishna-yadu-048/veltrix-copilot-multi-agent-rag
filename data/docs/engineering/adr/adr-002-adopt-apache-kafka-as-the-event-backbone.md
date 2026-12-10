# ADR-002: Adopt Apache Kafka as the event backbone

- **Status:** Accepted
- **Date:** 02 May 2024
- **Author:** Anand Saxena
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
RabbitMQ could not sustain replay and throughput requirements above 500k msgs/s.

## Decision
Use Apache Kafka (managed MSK) with 7-day retention.

## Consequences
Higher operational complexity; enables stream replay.
