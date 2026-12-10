# VeltrixCore — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 3.0 — 03 Jun 2026

### New and improved
- German, Japanese and Bahasa Indonesia UI localisation
- SCIM user provisioning with Microsoft Entra ID and Okta
- Up to 35% faster page load times in the web console

### Fixes
- Fixed mobile push notifications not delivered on Android 14
- Fixed search not matching asset names containing hyphens
- Resolved intermittent 502 errors behind the API gateway
- Fixed timezone offset errors in scheduled reports around DST changes

## Version 2.4 — 28 Apr 2026

### New and improved
- Configurable data-retention periods per tenant
- Schema registry for sensor payloads
- Multi-protocol ingestion (MQTT, OPC-UA, Modbus TCP)

### Fixes
- Resolved slow login for users belonging to more than 200 groups
- Fixed incorrect pagination in the /v2/assets endpoint
- Resolved intermittent 502 errors behind the API gateway
- Fixed charts failing to render when a series contained null values

## Version 2.3 — 15 Jul 2025

### New and improved
- Webhooks now retry with exponential backoff (up to 8 attempts)
- Schema registry for sensor payloads
- Multi-protocol ingestion (MQTT, OPC-UA, Modbus TCP)

### Fixes
- Fixed duplicate alert notifications when rules overlapped
- Fixed search not matching asset names containing hyphens
- Fixed charts failing to render when a series contained null values
- Resolved a memory leak in the ingestion worker under sustained load

## Version 2.2 — 12 Mar 2025

### New and improved
- New public API endpoints for user management
- New audit-log export to CSV and SIEM
- Webhooks now retry with exponential backoff (up to 8 attempts)

### Fixes
- Resolved intermittent 502 errors behind the API gateway
- Fixed incorrect pagination in the /v2/assets endpoint

## Version 2.1 — 25 Nov 2024

### New and improved
- SCIM user provisioning with Microsoft Entra ID and Okta
- Dark mode for the web console
- Webhooks now retry with exponential backoff (up to 8 attempts)

### Fixes
- Fixed charts failing to render when a series contained null values
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed timezone offset errors in scheduled reports around DST changes
- Fixed mobile push notifications not delivered on Android 14

## Version 2.0 — 16 Sep 2024

### New and improved
- Two-factor authentication enforcement at tenant level
- Schema registry for sensor payloads
- Dark mode for the web console

### Fixes
- Resolved slow login for users belonging to more than 200 groups
- Fixed CSV exports truncating rows beyond 1,048,576
- Resolved intermittent 502 errors behind the API gateway
