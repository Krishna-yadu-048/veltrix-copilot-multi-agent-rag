# KB-VXC-002: Webhook calls from VeltrixCore fail with 401 Unauthorized

| Field | Value |
|---|---|
| Article ID | KB-VXC-002 |
| Product | VeltrixCore |
| Applies to | Versions 2.0 and later |
| Author | Revathi Narayanan |
| Last reviewed | 10 Jan 2026 |
| Audience | Customers and Support Engineers |


## Symptoms
Webhook deliveries show status 401 in the delivery log.

## Likely causes
1. The receiving endpoint's token was rotated
2. HMAC signature verification fails due to body modification by a proxy
3. Clock skew causes the signature timestamp to be rejected

## Resolution
1. Open Settings > Webhooks > Delivery log and inspect the response body.
2. Update the shared secret on both sides.
3. Ensure no proxy re-serialises the JSON body before verification.
4. Allow a timestamp tolerance of 5 minutes on the receiver.

## Escalation
If the steps above do not resolve the issue, open a ticket at support@veltrix.io with the tenant ID, affected device/user IDs, timestamps (UTC) and screenshots. Enterprise customers can call the 24x7 hotline for Priority 1 issues.
