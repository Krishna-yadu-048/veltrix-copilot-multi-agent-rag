# ADR-020: LLM gateway for all generative AI calls

- **Status:** Accepted
- **Date:** 05 Jan 2026
- **Author:** Karthik Patel
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Teams were calling LLM providers directly with inconsistent logging.

## Decision
All LLM calls go through an internal gateway that enforces redaction and logging.

## Consequences
Central controls; small latency overhead.
