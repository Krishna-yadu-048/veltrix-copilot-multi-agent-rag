# KB-TRC-002: Alerts from TraceChain are not received by email or SMS

| Field | Value |
|---|---|
| Article ID | KB-TRC-002 |
| Product | TraceChain |
| Applies to | Versions 3.0 and later |
| Author | Ashley Martinez |
| Last reviewed | 11 Oct 2026 |
| Audience | Customers and Support Engineers |


## Symptoms
Rules trigger in the event log, but users do not receive notifications.

## Likely causes
1. The user's notification preferences are muted or set to 'digest'
2. SMS delivery is not enabled for the tenant's country
3. Alert suppression window is active

## Resolution
1. Check the event log to confirm the rule fired.
2. Review the user's profile > Notifications settings.
3. Confirm the SMS country is in the supported list under Settings > Notifications.
4. Check for active maintenance windows that suppress alerts.

## Escalation
If the steps above do not resolve the issue, open a ticket at support@veltrix.io with the tenant ID, affected device/user IDs, timestamps (UTC) and screenshots. Enterprise customers can call the 24x7 hotline for Priority 1 issues.
