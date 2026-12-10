# ADR-003: Standardise on Go for backend services

- **Status:** Accepted
- **Date:** 19 Apr 2021
- **Author:** Bhavana Varghese
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Services were written in Java, Python and Node.js, increasing on-call burden.

## Decision
New backend services are written in Go; Python remains for data science.

## Consequences
Faster startup and lower memory; retraining required.
