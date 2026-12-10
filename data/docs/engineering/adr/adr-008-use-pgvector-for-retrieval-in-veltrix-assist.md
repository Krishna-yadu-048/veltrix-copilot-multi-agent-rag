# ADR-008: Use pgvector for retrieval in Veltrix Assist

- **Status:** Accepted
- **Date:** 26 Jul 2020
- **Author:** Nandini Narayanan
- **Approvers:** Vikram Menon, Suresh Abraham

## Context
The AI assistant needs vector search over manuals and tickets.

## Decision
Store embeddings in pgvector, falling back to Qdrant above 50M vectors.

## Consequences
Simple operations; may revisit at scale.
