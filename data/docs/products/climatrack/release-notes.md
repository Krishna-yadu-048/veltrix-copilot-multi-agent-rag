# ClimaTrack — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 7.0 — 24 Sep 2026

### New and improved
- Two-factor authentication enforcement at tenant level
- New public API endpoints for user management
- German, Japanese and Bahasa Indonesia UI localisation

### Fixes
- Resolved a memory leak in the ingestion worker under sustained load
- Resolved intermittent 502 errors behind the API gateway

## Version 6.4 — 20 Jun 2026

### New and improved
- Two-factor authentication enforcement at tenant level
- Custom roles with granular permissions
- German, Japanese and Bahasa Indonesia UI localisation

### Fixes
- Fixed incorrect pagination in the /v2/assets endpoint
- Fixed duplicate alert notifications when rules overlapped
- Corrected unit conversion for imperial pressure readings (psi)

## Version 6.3 — 05 Apr 2026

### New and improved
- SCIM user provisioning with Microsoft Entra ID and Okta
- Automatic emission factor library updates
- Custom roles with granular permissions

### Fixes
- Resolved slow login for users belonging to more than 200 groups
- Fixed charts failing to render when a series contained null values
- Resolved a memory leak in the ingestion worker under sustained load
- Fixed mobile push notifications not delivered on Android 14

## Version 6.2 — 09 May 2025

### New and improved
- New public API endpoints for user management
- BRSR, CSRD and GHG Protocol report templates
- Scope 1, 2 and 3 emissions calculation

### Fixes
- Fixed mobile push notifications not delivered on Android 14
- Fixed SSO redirect loop for users with multiple tenants
- Resolved a memory leak in the ingestion worker under sustained load
- Fixed charts failing to render when a series contained null values

## Version 6.1 — 16 Dec 2024

### New and improved
- BRSR, CSRD and GHG Protocol report templates
- Custom roles with granular permissions
- WCAG 2.1 AA accessibility improvements

### Fixes
- Fixed timezone offset errors in scheduled reports around DST changes
- Resolved a memory leak in the ingestion worker under sustained load
- Corrected unit conversion for imperial pressure readings (psi)

## Version 6.0 — 25 Oct 2024

### New and improved
- Configurable data-retention periods per tenant
- New audit-log export to CSV and SIEM
- Automatic emission factor library updates

### Fixes
- Fixed incorrect pagination in the /v2/assets endpoint
- Fixed charts failing to render when a series contained null values
- Resolved slow login for users belonging to more than 200 groups
