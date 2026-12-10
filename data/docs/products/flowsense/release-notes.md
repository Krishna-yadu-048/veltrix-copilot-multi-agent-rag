# FlowSense — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 6.0 — 14 Aug 2025

### New and improved
- WCAG 2.1 AA accessibility improvements
- New audit-log export to CSV and SIEM
- New public API endpoints for user management

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed timezone offset errors in scheduled reports around DST changes
- Fixed SSO redirect loop for users with multiple tenants
- Fixed incorrect pagination in the /v2/assets endpoint

## Version 5.4 — 05 Jun 2025

### New and improved
- New audit-log export to CSV and SIEM
- SCIM user provisioning with Microsoft Entra ID and Okta
- New public API endpoints for user management

### Fixes
- Fixed CSV exports truncating rows beyond 1,048,576
- Resolved intermittent 502 errors behind the API gateway

## Version 5.3 — 23 May 2025

### New and improved
- Dark mode for the web console
- Night-flow based leak detection
- German, Japanese and Bahasa Indonesia UI localisation

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Resolved slow login for users belonging to more than 200 groups
- Fixed incorrect pagination in the /v2/assets endpoint

## Version 5.2 — 04 May 2025

### New and improved
- Custom roles with granular permissions
- District metered area (DMA) balancing
- Two-factor authentication enforcement at tenant level

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed search not matching asset names containing hyphens
- Fixed SSO redirect loop for users with multiple tenants

## Version 5.1 — 21 Jul 2024

### New and improved
- Custom roles with granular permissions
- Configurable data-retention periods per tenant
- Night-flow based leak detection

### Fixes
- Fixed charts failing to render when a series contained null values
- Fixed SSO redirect loop for users with multiple tenants
- Corrected unit conversion for imperial pressure readings (psi)
- Fixed CSV exports truncating rows beyond 1,048,576

## Version 5.0 — 18 Apr 2024

### New and improved
- New public API endpoints for user management
- Dark mode for the web console
- Up to 35% faster page load times in the web console

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Resolved a memory leak in the ingestion worker under sustained load
- Fixed charts failing to render when a series contained null values
