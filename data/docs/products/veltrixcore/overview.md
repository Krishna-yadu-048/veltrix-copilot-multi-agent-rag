# VeltrixCore — Product Overview

> The unified data backbone for industrial telemetry.

VeltrixCore ingests, normalises and stores time-series telemetry from industrial sensors and PLCs. It is the foundation every other Veltrix application builds on, providing the device registry, a rule engine and query APIs.

| Attribute | Value |
|---|---|
| Category | Industrial IoT Data Platform |
| Product code | VXC |
| Launched | 2015 |
| Current version | 3.0 (released 03 Jun 2026) |
| Product owner | Shreya Mehta |
| Engineering lead | Anand Saxena |
| Data science partner | Midhun Mehta |
| Deployment | SaaS (multi-tenant), dedicated cloud, on-premises (Kubernetes) |
| Uptime SLA | 99.95% |


## Key capabilities
- Multi-protocol ingestion (MQTT, OPC-UA, Modbus TCP)
- Time-series storage with 13 months of hot retention
- Schema registry for sensor payloads
- Rule engine with sub-second alerting
- REST and GraphQL query APIs
- Multi-site tenancy with role-based access control

## Performance
VeltrixCore up to 2 million data points per second per cluster.

## Related documents
[Pricing](pricing.md) · [Technical specs](technical-specs.md) · [Release notes](release-notes.md) · [FAQ](faq.md) · [Troubleshooting](troubleshooting.md)
