# KB-ATL-003: API requests to Atlas BI return HTTP 429 Too Many Requests

| Field | Value |
|---|---|
| Article ID | KB-ATL-003 |
| Product | Atlas BI |
| Applies to | Versions 4.0 and later |
| Author | Revathi Narayanan |
| Last reviewed | 30 Aug 2026 |
| Audience | Customers and Support Engineers |


## Symptoms
Integrations intermittently fail with HTTP 429 and a `Retry-After` header.

## Likely causes
1. The client exceeds the rate limit of 3000 requests per minute per API key
2. Several integrations share one API key
3. Polling instead of using webhooks

## Resolution
1. Check the `X-RateLimit-Remaining` response header to monitor usage.
2. Honour the `Retry-After` header and implement exponential backoff.
3. Create separate API keys per integration under Settings > API Keys.
4. Switch from polling to webhooks where possible.
5. Enterprise customers can request a temporary limit increase through their CSM.

## Escalation
If the steps above do not resolve the issue, open a ticket at support@veltrix.io with the tenant ID, affected device/user IDs, timestamps (UTC) and screenshots. Enterprise customers can call the 24x7 hotline for Priority 1 issues.
