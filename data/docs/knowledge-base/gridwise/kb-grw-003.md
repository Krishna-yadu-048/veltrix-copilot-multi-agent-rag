# KB-GRW-003: Unable to invite new users to GridWise

| Field | Value |
|---|---|
| Article ID | KB-GRW-003 |
| Product | GridWise |
| Applies to | Versions 2.0 and later |
| Author | Fathima Banerjee |
| Last reviewed | 26 Mar 2026 |
| Audience | Customers and Support Engineers |


## Symptoms
The 'Invite user' button is disabled or returns 'Seat limit reached'.

## Likely causes
1. The tenant has used all licensed seats
2. The inviter lacks the 'User Admin' role
3. The email domain is not on the tenant's allowed-domains list

## Resolution
1. Check seat usage under Settings > Subscription.
2. Deactivate unused accounts or contact your account executive to add seats.
3. Ask a tenant admin to grant the 'User Admin' role.
4. Add the domain under Settings > Security > Allowed domains.

## Escalation
If the steps above do not resolve the issue, open a ticket at support@veltrix.io with the tenant ID, affected device/user IDs, timestamps (UTC) and screenshots. Enterprise customers can call the 24x7 hotline for Priority 1 issues.
