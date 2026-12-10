# Atlas BI — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 5.0 — 09 Oct 2026

### New and improved
- Two-factor authentication enforcement at tenant level
- Drag-and-drop dashboard builder
- Scheduled PDF and email reports

### Fixes
- Fixed SSO redirect loop for users with multiple tenants
- Fixed incorrect pagination in the /v2/assets endpoint
- Corrected unit conversion for imperial pressure readings (psi)
- Resolved a memory leak in the ingestion worker under sustained load

## Version 4.4 — 01 Aug 2026

### New and improved
- New public API endpoints for user management
- Dark mode for the web console
- Custom roles with granular permissions

### Fixes
- Fixed timezone offset errors in scheduled reports around DST changes
- Resolved a memory leak in the ingestion worker under sustained load
- Resolved slow login for users belonging to more than 200 groups

## Version 4.3 — 11 May 2026

### New and improved
- Webhooks now retry with exponential backoff (up to 8 attempts)
- OEE (availability, performance, quality) widgets
- Bulk import via CSV of up to 50,000 rows

### Fixes
- Fixed mobile push notifications not delivered on Android 14
- Fixed SSO redirect loop for users with multiple tenants

## Version 4.2 — 30 Sep 2025

### New and improved
- Webhooks now retry with exponential backoff (up to 8 attempts)
- Drag-and-drop dashboard builder
- New public API endpoints for user management

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed charts failing to render when a series contained null values
- Resolved intermittent 502 errors behind the API gateway

## Version 4.1 — 21 Mar 2025

### New and improved
- Up to 35% faster page load times in the web console
- Custom roles with granular permissions
- German, Japanese and Bahasa Indonesia UI localisation

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed SSO redirect loop for users with multiple tenants
- Fixed charts failing to render when a series contained null values
- Fixed timezone offset errors in scheduled reports around DST changes

## Version 4.0 — 25 Feb 2024

### New and improved
- WCAG 2.1 AA accessibility improvements
- SCIM user provisioning with Microsoft Entra ID and Okta
- Dark mode for the web console

### Fixes
- Fixed timezone offset errors in scheduled reports around DST changes
- Fixed SSO redirect loop for users with multiple tenants
