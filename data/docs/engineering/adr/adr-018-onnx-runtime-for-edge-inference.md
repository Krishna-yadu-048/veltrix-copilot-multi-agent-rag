# ADR-018: ONNX Runtime for edge inference

- **Status:** Accepted
- **Date:** 11 Apr 2022
- **Author:** Gaurav Saxena
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Models from different frameworks were hard to deploy to the edge.

## Decision
Export models to ONNX and run with ONNX Runtime on EdgeLink.

## Consequences
Portable; some operators unsupported.
