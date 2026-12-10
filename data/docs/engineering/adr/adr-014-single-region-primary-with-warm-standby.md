# ADR-014: Single-region primary with warm standby

- **Status:** Accepted
- **Date:** 30 Apr 2022
- **Author:** Reshma Mathew
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Active-active was costly for most products.

## Decision
Primary in ap-south-1 with warm standby in ap-southeast-1; RTO 4 hours.

## Consequences
Lower cost; longer recovery than active-active.
