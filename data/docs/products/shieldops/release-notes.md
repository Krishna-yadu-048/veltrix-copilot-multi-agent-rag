# ShieldOps — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 6.0 — 09 Apr 2026

### New and improved
- Vulnerability matching against ICS advisories
- New audit-log export to CSV and SIEM
- Up to 35% faster page load times in the web console

### Fixes
- Fixed SSO redirect loop for users with multiple tenants
- Fixed duplicate alert notifications when rules overlapped

## Version 5.4 — 25 Mar 2026

### New and improved
- Custom roles with granular permissions
- Passive OT asset discovery
- German, Japanese and Bahasa Indonesia UI localisation

### Fixes
- Fixed SSO redirect loop for users with multiple tenants
- Resolved a memory leak in the ingestion worker under sustained load
- Fixed incorrect pagination in the /v2/assets endpoint

## Version 5.3 — 10 Mar 2026

### New and improved
- New public API endpoints for user management
- Bulk import via CSV of up to 50,000 rows
- New audit-log export to CSV and SIEM

### Fixes
- Fixed CSV exports truncating rows beyond 1,048,576
- Fixed SSO redirect loop for users with multiple tenants
- Fixed duplicate alert notifications when rules overlapped

## Version 5.2 — 23 Dec 2025

### New and improved
- Two-factor authentication enforcement at tenant level
- Bulk import via CSV of up to 50,000 rows
- Custom roles with granular permissions

### Fixes
- Fixed duplicate alert notifications when rules overlapped
- Resolved a memory leak in the ingestion worker under sustained load

## Version 5.1 — 16 May 2025

### New and improved
- Up to 35% faster page load times in the web console
- Deep packet inspection for 40+ industrial protocols
- Vulnerability matching against ICS advisories

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Resolved a memory leak in the ingestion worker under sustained load
- Fixed incorrect pagination in the /v2/assets endpoint

## Version 5.0 — 27 Feb 2025

### New and improved
- New audit-log export to CSV and SIEM
- Bulk import via CSV of up to 50,000 rows
- Deep packet inspection for 40+ industrial protocols

### Fixes
- Resolved intermittent 502 errors behind the API gateway
- Fixed duplicate alert notifications when rules overlapped
- Resolved a memory leak in the ingestion worker under sustained load
