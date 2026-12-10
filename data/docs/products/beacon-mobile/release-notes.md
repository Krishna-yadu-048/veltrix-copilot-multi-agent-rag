# Beacon Mobile — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 4.0 — 12 Aug 2025

### New and improved
- Bulk import via CSV of up to 50,000 rows
- QR/NFC asset lookup
- Two-factor authentication enforcement at tenant level

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed timezone offset errors in scheduled reports around DST changes
- Fixed SSO redirect loop for users with multiple tenants

## Version 3.4 — 07 Apr 2025

### New and improved
- Two-factor authentication enforcement at tenant level
- German, Japanese and Bahasa Indonesia UI localisation
- Digital checklists with photo evidence

### Fixes
- Fixed duplicate alert notifications when rules overlapped
- Fixed incorrect pagination in the /v2/assets endpoint
- Fixed mobile push notifications not delivered on Android 14
- Resolved a memory leak in the ingestion worker under sustained load

## Version 3.3 — 02 Jul 2024

### New and improved
- German, Japanese and Bahasa Indonesia UI localisation
- QR/NFC asset lookup
- Offline-first work orders

### Fixes
- Fixed charts failing to render when a series contained null values
- Fixed search not matching asset names containing hyphens

## Version 3.2 — 07 Apr 2024

### New and improved
- Custom roles with granular permissions
- Bulk import via CSV of up to 50,000 rows
- Two-factor authentication enforcement at tenant level

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed SSO redirect loop for users with multiple tenants
- Fixed mobile push notifications not delivered on Android 14
- Resolved intermittent 502 errors behind the API gateway

## Version 3.1 — 23 Mar 2024

### New and improved
- Bulk import via CSV of up to 50,000 rows
- SCIM user provisioning with Microsoft Entra ID and Okta
- Offline-first work orders

### Fixes
- Fixed incorrect pagination in the /v2/assets endpoint
- Fixed CSV exports truncating rows beyond 1,048,576
- Resolved intermittent 502 errors behind the API gateway

## Version 3.0 — 23 Jan 2024

### New and improved
- Custom roles with granular permissions
- Digital checklists with photo evidence
- German, Japanese and Bahasa Indonesia UI localisation

### Fixes
- Fixed duplicate alert notifications when rules overlapped
- Corrected unit conversion for imperial pressure readings (psi)
