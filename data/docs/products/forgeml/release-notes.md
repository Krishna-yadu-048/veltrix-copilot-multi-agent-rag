# ForgeML — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 3.0 — 09 May 2026

### New and improved
- Model leaderboard with explainability (SHAP)
- Dark mode for the web console
- One-click deployment to cloud or EdgeLink

### Fixes
- Fixed SSO redirect loop for users with multiple tenants
- Fixed incorrect pagination in the /v2/assets endpoint
- Resolved intermittent 502 errors behind the API gateway

## Version 2.4 — 22 Jun 2025

### New and improved
- Automated feature engineering for time series
- Webhooks now retry with exponential backoff (up to 8 attempts)
- Custom roles with granular permissions

### Fixes
- Resolved intermittent 502 errors behind the API gateway
- Fixed incorrect pagination in the /v2/assets endpoint
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed duplicate alert notifications when rules overlapped

## Version 2.3 — 18 Jun 2025

### New and improved
- Up to 35% faster page load times in the web console
- Custom roles with granular permissions
- New public API endpoints for user management

### Fixes
- Fixed mobile push notifications not delivered on Android 14
- Resolved slow login for users belonging to more than 200 groups
- Fixed charts failing to render when a series contained null values
- Resolved intermittent 502 errors behind the API gateway

## Version 2.2 — 29 May 2025

### New and improved
- Dark mode for the web console
- Two-factor authentication enforcement at tenant level
- Automated feature engineering for time series

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed mobile push notifications not delivered on Android 14
- Fixed SSO redirect loop for users with multiple tenants
- Fixed incorrect pagination in the /v2/assets endpoint

## Version 2.1 — 21 May 2025

### New and improved
- German, Japanese and Bahasa Indonesia UI localisation
- Bulk import via CSV of up to 50,000 rows
- Webhooks now retry with exponential backoff (up to 8 attempts)

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed mobile push notifications not delivered on Android 14
- Resolved intermittent 502 errors behind the API gateway
- Resolved slow login for users belonging to more than 200 groups

## Version 2.0 — 31 Jan 2025

### New and improved
- Webhooks now retry with exponential backoff (up to 8 attempts)
- New audit-log export to CSV and SIEM
- German, Japanese and Bahasa Indonesia UI localisation

### Fixes
- Fixed search not matching asset names containing hyphens
- Fixed charts failing to render when a series contained null values
- Fixed timezone offset errors in scheduled reports around DST changes
- Resolved intermittent 502 errors behind the API gateway
