# ADR-019: Store secrets in HashiCorp Vault

- **Status:** Accepted
- **Date:** 19 Oct 2019
- **Author:** Abhishek Reddy
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
Secrets were stored in environment files.

## Decision
All application secrets live in Vault with dynamic database credentials.

## Consequences
Improved security; Vault is a critical dependency.
