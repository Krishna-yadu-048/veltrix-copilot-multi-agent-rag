# KB-VXC-003: SSO login to VeltrixCore fails with 'SAML response invalid'

| Field | Value |
|---|---|
| Article ID | KB-VXC-003 |
| Product | VeltrixCore |
| Applies to | Versions 2.0 and later |
| Author | Revathi Narayanan |
| Last reviewed | 20 Aug 2026 |
| Audience | Customers and Support Engineers |


## Symptoms
Users are redirected back to the login page with the error 'SAML response invalid' after authenticating with their identity provider.

## Likely causes
1. The identity provider's signing certificate was rotated but not updated in Veltrix
2. Clock skew of more than 3 minutes between the IdP and Veltrix
3. Incorrect Assertion Consumer Service (ACS) URL configured in the IdP

## Resolution
1. Ask a tenant admin to open Settings > Security > SSO and compare the certificate fingerprint with the IdP metadata.
2. Upload the new IdP metadata XML if the certificate has changed.
3. Verify the ACS URL is exactly `https://login.veltrix.io/saml/acs/<tenant-id>`.
4. Use the 'Test SSO' button and download the SAML trace for analysis.

## Escalation
If the steps above do not resolve the issue, open a ticket at support@veltrix.io with the tenant ID, affected device/user IDs, timestamps (UTC) and screenshots. Enterprise customers can call the 24x7 hotline for Priority 1 issues.
