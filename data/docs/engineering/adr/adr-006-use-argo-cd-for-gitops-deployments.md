# ADR-006: Use Argo CD for GitOps deployments

- **Status:** Accepted
- **Date:** 24 Jun 2026
- **Author:** Manish Joshi
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Manual kubectl deploys caused configuration drift.

## Decision
All Kubernetes deployments go through Argo CD.

## Consequences
Auditable deploys; learning curve.
