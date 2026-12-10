# Password and Authentication Policy

| Field | Value |
|---|---|
| Policy ID | POL-SEC-002 |
| Version | 3.0 |
| Status | Active |
| Effective date | 01 Jan 2025 |
| Policy owner | Kenji Tan (Chief Information Security Officer) |
| Next review | 01 Jan 2026 |
| Applies to | All employees, contractors and interns of Veltrix Systems worldwide unless stated otherwise |


## 1. Purpose
The purpose of this policy is to define authentication requirements for all Veltrix systems.

## 2. Scope
This policy applies to everyone working for or on behalf of Veltrix Systems, in every office (Bengaluru, Kochi, Pune, Singapore, Berlin, Austin) and while working remotely. Where local law is more generous or stricter, local law prevails.

## 3. Policy statements
3.1. All workforce applications use single sign-on through Okta with **phishing-resistant MFA** (FIDO2 security keys or Okta Verify with number matching).
3.2. Passwords must be at least **14 characters**; passphrases are encouraged.
3.3. Passwords are not rotated on a schedule but must be changed immediately if compromise is suspected.
3.4. Accounts are locked after **10 failed attempts** within 15 minutes.
3.5. Shared accounts are prohibited; service accounts must be registered with IT & Security and use vault-managed secrets.

## 4. Roles and responsibilities
- **Employees** must read, understand and follow this policy.
- **Managers** ensure their teams comply and escalate exceptions.
- **Chief Information Security Officer** owns this policy and approves exceptions.

## 5. Exceptions
Exceptions must be requested in writing (PeopleHub > Policy Exceptions) and approved by the policy owner. Approved exceptions are valid for a maximum of 12 months.

## 6. Non-compliance
Violations may result in disciplinary action up to and including termination of employment, and may be reported to authorities where required by law.

## 7. Related policies
- [Open Source Contribution Policy](pol-eng-002-open-source-contribution-policy.md) (POL-ENG-002)
- [Conflict of Interest Policy](pol-leg-002-conflict-of-interest-policy.md) (POL-LEG-002)

## 8. Revision history
| Version | Date | Change |
|---|---|---|
| 1.0 | 02 Jan 2023 | Initial release |
| 2.0 | 02 Jan 2024 | Annual review and updates |
| 3.0 | 01 Jan 2025 | Current version |
