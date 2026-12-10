# Code Review and Release Policy

| Field | Value |
|---|---|
| Policy ID | POL-ENG-001 |
| Version | 2.2 |
| Status | Active |
| Effective date | 15 Jan 2025 |
| Policy owner | Vikram Menon (Chief Technology Officer & Co-founder) |
| Next review | 15 Jan 2026 |
| Applies to | All employees, contractors and interns of Veltrix Systems worldwide unless stated otherwise |


## 1. Purpose
The purpose of this policy is to ensure code changes are reviewed, tested and released safely.

## 2. Scope
This policy applies to everyone working for or on behalf of Veltrix Systems, in every office (Bengaluru, Kochi, Pune, Singapore, Berlin, Austin) and while working remotely. Where local law is more generous or stricter, local law prevails.

## 3. Policy statements
3.1. Every change to a production repository requires at least **1 approving review** (2 for changes touching authentication, billing or security).
3.2. All CI checks (unit tests, lint, SAST, dependency scan) must pass before merge.
3.3. Production releases use progressive rollouts: **5% → 25% → 100%** of tenants, with at least 1 hour between stages.
3.4. A **change freeze** applies from 20 December to 5 January and during the last 3 working days of each fiscal quarter, except for emergency fixes approved by the VP of Engineering.
3.5. Hotfixes must be followed by a regular PR merged into main within 2 working days.

## 4. Roles and responsibilities
- **Employees** must read, understand and follow this policy.
- **Managers** ensure their teams comply and escalate exceptions.
- **Chief Technology Officer & Co-founder** owns this policy and approves exceptions.

## 5. Exceptions
Exceptions must be requested in writing (PeopleHub > Policy Exceptions) and approved by the policy owner. Approved exceptions are valid for a maximum of 12 months.

## 6. Non-compliance
Violations may result in disciplinary action up to and including termination of employment, and may be reported to authorities where required by law.

## 7. Related policies
- [Employee Referral Policy](pol-hr-007-employee-referral-policy.md) (POL-HR-007)
- [Expense Reimbursement Policy](pol-fin-002-expense-reimbursement-policy.md) (POL-FIN-002)

## 8. Revision history
| Version | Date | Change |
|---|---|---|
| 1.0 | 16 Jan 2024 | Initial release |
| 2.2 | 15 Jan 2025 | Current version |
