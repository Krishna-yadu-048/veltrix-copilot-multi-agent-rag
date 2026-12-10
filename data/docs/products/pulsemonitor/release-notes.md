# PulseMonitor — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 7.0 — 04 Jun 2026

### New and improved
- Two-factor authentication enforcement at tenant level
- Bulk import via CSV of up to 50,000 rows
- Custom roles with granular permissions

### Fixes
- Resolved a memory leak in the ingestion worker under sustained load
- Fixed timezone offset errors in scheduled reports around DST changes
- Fixed SSO redirect loop for users with multiple tenants
- Resolved slow login for users belonging to more than 200 groups

## Version 6.4 — 01 Jun 2026

### New and improved
- New audit-log export to CSV and SIEM
- Up to 35% faster page load times in the web console
- Automatic anomaly baselining in 14 days

### Fixes
- Fixed duplicate alert notifications when rules overlapped
- Fixed timezone offset errors in scheduled reports around DST changes
- Fixed charts failing to render when a series contained null values
- Resolved intermittent 502 errors behind the API gateway

## Version 6.3 — 20 Apr 2026

### New and improved
- Up to 35% faster page load times in the web console
- Vibration spectrum (FFT) analysis
- Bulk import via CSV of up to 50,000 rows

### Fixes
- Fixed SSO redirect loop for users with multiple tenants
- Fixed charts failing to render when a series contained null values
- Resolved slow login for users belonging to more than 200 groups

## Version 6.2 — 29 Jun 2024

### New and improved
- New public API endpoints for user management
- Dark mode for the web console
- Two-factor authentication enforcement at tenant level

### Fixes
- Fixed SSO redirect loop for users with multiple tenants
- Fixed mobile push notifications not delivered on Android 14

## Version 6.1 — 19 May 2024

### New and improved
- New audit-log export to CSV and SIEM
- Two-factor authentication enforcement at tenant level
- Automatic anomaly baselining in 14 days

### Fixes
- Fixed incorrect pagination in the /v2/assets endpoint
- Resolved a memory leak in the ingestion worker under sustained load
- Fixed CSV exports truncating rows beyond 1,048,576

## Version 6.0 — 22 Jan 2024

### New and improved
- Bulk import via CSV of up to 50,000 rows
- Remaining useful life (RUL) forecasting
- Vibration spectrum (FFT) analysis

### Fixes
- Fixed charts failing to render when a series contained null values
- Fixed search not matching asset names containing hyphens
- Resolved a memory leak in the ingestion worker under sustained load
- Fixed incorrect pagination in the /v2/assets endpoint
