# Platform Architecture Overview

Veltrix products share a common platform:

1. **Edge layer** — EdgeLink Gateways collect data via OPC-UA, Modbus and MQTT and run containerised apps (ADR-010) with ONNX models (ADR-018).
2. **Ingestion** — MQTT brokers feed Apache Kafka (ADR-002).
3. **Storage** — TimescaleDB for telemetry (ADR-001), ClickHouse for BI rollups (ADR-015), schema-per-tenant isolation (ADR-007).
4. **Services** — Go microservices communicating over gRPC (ADR-003, ADR-004), deployed to Kubernetes via Argo CD (ADR-006).
5. **AI** — Veltrix Assist uses pgvector retrieval (ADR-008) behind an LLM gateway (ADR-020).
6. **Observability** — OpenTelemetry everywhere (ADR-005).

Primary region is AWS Mumbai with warm standby in Singapore (ADR-014). EU customers are served from Frankfurt.
