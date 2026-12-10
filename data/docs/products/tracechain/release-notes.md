# TraceChain — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 4.0 — 31 Oct 2025

### New and improved
- Dark mode for the web console
- Up to 35% faster page load times in the web console
- WCAG 2.1 AA accessibility improvements

### Fixes
- Fixed incorrect pagination in the /v2/assets endpoint
- Resolved slow login for users belonging to more than 200 groups
- Fixed charts failing to render when a series contained null values
- Fixed timezone offset errors in scheduled reports around DST changes

## Version 3.4 — 21 Feb 2025

### New and improved
- New public API endpoints for user management
- Forward and backward batch genealogy
- Bulk import via CSV of up to 50,000 rows

### Fixes
- Resolved intermittent 502 errors behind the API gateway
- Fixed mobile push notifications not delivered on Android 14
- Resolved slow login for users belonging to more than 200 groups

## Version 3.3 — 27 Dec 2024

### New and improved
- GS1 barcode and RFID support
- Bulk import via CSV of up to 50,000 rows
- German, Japanese and Bahasa Indonesia UI localisation

### Fixes
- Fixed SSO redirect loop for users with multiple tenants
- Fixed duplicate alert notifications when rules overlapped

## Version 3.2 — 03 Oct 2024

### New and improved
- Webhooks now retry with exponential backoff (up to 8 attempts)
- WCAG 2.1 AA accessibility improvements
- GS1 barcode and RFID support

### Fixes
- Fixed SSO redirect loop for users with multiple tenants
- Resolved slow login for users belonging to more than 200 groups
- Fixed duplicate alert notifications when rules overlapped
- Fixed search not matching asset names containing hyphens

## Version 3.1 — 02 Apr 2024

### New and improved
- New public API endpoints for user management
- New audit-log export to CSV and SIEM
- Recall simulation in under 60 seconds

### Fixes
- Resolved slow login for users belonging to more than 200 groups
- Fixed charts failing to render when a series contained null values
- Fixed search not matching asset names containing hyphens

## Version 3.0 — 08 Feb 2024

### New and improved
- Up to 35% faster page load times in the web console
- SCIM user provisioning with Microsoft Entra ID and Okta
- Bulk import via CSV of up to 50,000 rows

### Fixes
- Fixed CSV exports truncating rows beyond 1,048,576
- Fixed charts failing to render when a series contained null values
- Fixed search not matching asset names containing hyphens
