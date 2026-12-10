# EdgeLink Gateway — Release Notes

Releases are listed newest first. Version numbering follows MAJOR.MINOR.

## Version 5.0 — 09 Aug 2026

### New and improved
- Operating range -30°C to 70°C, IP40 enclosure
- WCAG 2.1 AA accessibility improvements
- Store-and-forward buffer of up to 7 days

### Fixes
- Fixed mobile push notifications not delivered on Android 14
- Fixed search not matching asset names containing hyphens
- Corrected unit conversion for imperial pressure readings (psi)
- Resolved a memory leak in the ingestion worker under sustained load

## Version 4.4 — 10 Jun 2026

### New and improved
- New audit-log export to CSV and SIEM
- New public API endpoints for user management
- Bulk import via CSV of up to 50,000 rows

### Fixes
- Corrected unit conversion for imperial pressure readings (psi)
- Resolved slow login for users belonging to more than 200 groups

## Version 4.3 — 06 Sep 2025

### New and improved
- Up to 35% faster page load times in the web console
- Webhooks now retry with exponential backoff (up to 8 attempts)
- Two-factor authentication enforcement at tenant level

### Fixes
- Resolved a memory leak in the ingestion worker under sustained load
- Fixed search not matching asset names containing hyphens

## Version 4.2 — 07 Jul 2025

### New and improved
- Dark mode for the web console
- German, Japanese and Bahasa Indonesia UI localisation
- Store-and-forward buffer of up to 7 days

### Fixes
- Resolved intermittent 502 errors behind the API gateway
- Fixed timezone offset errors in scheduled reports around DST changes

## Version 4.1 — 04 Jul 2024

### New and improved
- Dual Ethernet, RS-485, 4G LTE and Wi-Fi
- Store-and-forward buffer of up to 7 days
- New public API endpoints for user management

### Fixes
- Fixed mobile push notifications not delivered on Android 14
- Fixed charts failing to render when a series contained null values
- Fixed incorrect pagination in the /v2/assets endpoint

## Version 4.0 — 14 Mar 2024

### New and improved
- German, Japanese and Bahasa Indonesia UI localisation
- Operating range -30°C to 70°C, IP40 enclosure
- Configurable data-retention periods per tenant

### Fixes
- Fixed duplicate alert notifications when rules overlapped
- Resolved a memory leak in the ingestion worker under sustained load
