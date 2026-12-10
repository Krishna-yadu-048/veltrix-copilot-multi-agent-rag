# GridWise — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 3.0 — 03 Mar 2026

### New and improved
- WCAG 2.1 AA accessibility improvements
- Automated demand-response actions
- Configurable data-retention periods per tenant

### Fixes
- Fixed CSV exports truncating rows beyond 1,048,576
- Resolved slow login for users belonging to more than 200 groups

## Version 2.4 — 07 Jan 2026

### New and improved
- SCIM user provisioning with Microsoft Entra ID and Okta
- New public API endpoints for user management
- WCAG 2.1 AA accessibility improvements

### Fixes
- Fixed search not matching asset names containing hyphens
- Resolved slow login for users belonging to more than 200 groups

## Version 2.3 — 08 Dec 2025

### New and improved
- New audit-log export to CSV and SIEM
- Dark mode for the web console
- Peak demand forecasting

### Fixes
- Fixed timezone offset errors in scheduled reports around DST changes
- Corrected unit conversion for imperial pressure readings (psi)
- Resolved intermittent 502 errors behind the API gateway

## Version 2.2 — 30 Jul 2025

### New and improved
- Peak demand forecasting
- Sub-metering dashboards down to machine level
- Two-factor authentication enforcement at tenant level

### Fixes
- Fixed mobile push notifications not delivered on Android 14
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed SSO redirect loop for users with multiple tenants
- Fixed search not matching asset names containing hyphens

## Version 2.1 — 30 Sep 2024

### New and improved
- Custom roles with granular permissions
- WCAG 2.1 AA accessibility improvements
- Configurable data-retention periods per tenant

### Fixes
- Fixed search not matching asset names containing hyphens
- Fixed charts failing to render when a series contained null values
- Fixed timezone offset errors in scheduled reports around DST changes
- Fixed CSV exports truncating rows beyond 1,048,576

## Version 2.0 — 08 Feb 2024

### New and improved
- Custom roles with granular permissions
- Up to 35% faster page load times in the web console
- Bulk import via CSV of up to 50,000 rows

### Fixes
- Fixed mobile push notifications not delivered on Android 14
- Fixed timezone offset errors in scheduled reports around DST changes
- Fixed search not matching asset names containing hyphens
- Corrected unit conversion for imperial pressure readings (psi)
