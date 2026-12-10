# KB-CLT-002: Timestamps appear shifted in ClimaTrack

| Field | Value |
|---|---|
| Article ID | KB-CLT-002 |
| Product | ClimaTrack |
| Applies to | Versions 6.0 and later |
| Author | Fathima Banerjee |
| Last reviewed | 23 Sep 2026 |
| Audience | Customers and Support Engineers |


## Symptoms
Data points or events appear several hours off from the actual time.

## Likely causes
1. The device sends local time without a timezone offset
2. The user profile timezone differs from the site timezone
3. Daylight-saving transitions in the source system

## Resolution
1. Configure devices to send timestamps in UTC (ISO 8601 with 'Z').
2. Set the site timezone under Sites > Settings.
3. Ask users to check Profile > Preferences > Timezone.
4. For historical data, use the 'Re-index time' tool (Admin only).

## Escalation
If the steps above do not resolve the issue, open a ticket at support@veltrix.io with the tenant ID, affected device/user IDs, timestamps (UTC) and screenshots. Enterprise customers can call the 24x7 hotline for Priority 1 issues.
