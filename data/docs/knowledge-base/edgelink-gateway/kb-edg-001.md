# KB-EDG-001: Data export from EdgeLink Gateway is stuck in 'Processing'

| Field | Value |
|---|---|
| Article ID | KB-EDG-001 |
| Product | EdgeLink Gateway |
| Applies to | Versions 4.0 and later |
| Author | Divya Pillai |
| Last reviewed | 29 Oct 2026 |
| Audience | Customers and Support Engineers |


## Symptoms
An export job stays in 'Processing' for more than 2 hours.

## Likely causes
1. Export exceeds 50 GB and must be split
2. Destination bucket permissions changed
3. Export queue is backed up during month-end

## Resolution
1. Cancel the job and re-run with a smaller date range.
2. Verify the IAM role or SAS token for the destination still has write access.
3. Check status.veltrix.io for queue delays.
4. If still stuck after 6 hours, open a P3 ticket with the export job ID.

## Escalation
If the steps above do not resolve the issue, open a ticket at support@veltrix.io with the tenant ID, affected device/user IDs, timestamps (UTC) and screenshots. Enterprise customers can call the 24x7 hotline for Priority 1 issues.
