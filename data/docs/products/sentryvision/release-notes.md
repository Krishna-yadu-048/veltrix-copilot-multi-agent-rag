# SentryVision — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 7.0 — 19 Jul 2026

### New and improved
- SCIM user provisioning with Microsoft Entra ID and Okta
- Webhooks now retry with exponential backoff (up to 8 attempts)
- Two-factor authentication enforcement at tenant level

### Fixes
- Fixed mobile push notifications not delivered on Android 14
- Resolved a memory leak in the ingestion worker under sustained load
- Corrected unit conversion for imperial pressure readings (psi)

## Version 6.4 — 04 May 2026

### New and improved
- SCIM user provisioning with Microsoft Entra ID and Okta
- German, Japanese and Bahasa Indonesia UI localisation
- New audit-log export to CSV and SIEM

### Fixes
- Fixed incorrect pagination in the /v2/assets endpoint
- Fixed CSV exports truncating rows beyond 1,048,576
- Fixed charts failing to render when a series contained null values
- Corrected unit conversion for imperial pressure readings (psi)

## Version 6.3 — 03 Feb 2026

### New and improved
- Forklift-pedestrian proximity detection
- New audit-log export to CSV and SIEM
- Bulk import via CSV of up to 50,000 rows

### Fixes
- Fixed SSO redirect loop for users with multiple tenants
- Fixed incorrect pagination in the /v2/assets endpoint
- Fixed CSV exports truncating rows beyond 1,048,576

## Version 6.2 — 09 Oct 2025

### New and improved
- German, Japanese and Bahasa Indonesia UI localisation
- SCIM user provisioning with Microsoft Entra ID and Okta
- Restricted-zone intrusion alerts

### Fixes
- Fixed incorrect pagination in the /v2/assets endpoint
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed SSO redirect loop for users with multiple tenants

## Version 6.1 — 26 Oct 2024

### New and improved
- Forklift-pedestrian proximity detection
- Up to 35% faster page load times in the web console
- Bulk import via CSV of up to 50,000 rows

### Fixes
- Fixed duplicate alert notifications when rules overlapped
- Fixed mobile push notifications not delivered on Android 14
- Fixed charts failing to render when a series contained null values
- Resolved intermittent 502 errors behind the API gateway

## Version 6.0 — 10 Mar 2024

### New and improved
- German, Japanese and Bahasa Indonesia UI localisation
- Two-factor authentication enforcement at tenant level
- SCIM user provisioning with Microsoft Entra ID and Okta

### Fixes
- Fixed timezone offset errors in scheduled reports around DST changes
- Fixed SSO redirect loop for users with multiple tenants
