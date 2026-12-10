# KB-BCN-001: Scheduled reports from Beacon Mobile are not delivered

| Field | Value |
|---|---|
| Article ID | KB-BCN-001 |
| Product | Beacon Mobile |
| Applies to | Versions 3.0 and later |
| Author | Ashley Martinez |
| Last reviewed | 24 Jan 2026 |
| Audience | Customers and Support Engineers |


## Symptoms
Recipients do not receive the scheduled PDF or email report at the expected time.

## Likely causes
1. Recipient mail server rejects messages larger than 10 MB
2. The report owner's account was deactivated
3. The schedule uses a timezone different from the recipient's

## Resolution
1. Open Reports > Schedules and check the 'Last run' status.
2. If the owner was deactivated, transfer ownership to an active user.
3. Reduce the attachment size by limiting the date range, or switch to 'link only' delivery.
4. Ask recipients to allow-list reports@veltrix.io.

## Escalation
If the steps above do not resolve the issue, open a ticket at support@veltrix.io with the tenant ID, affected device/user IDs, timestamps (UTC) and screenshots. Enterprise customers can call the 24x7 hotline for Priority 1 issues.
