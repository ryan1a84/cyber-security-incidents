# [Incident Record] Wad (와드) (restaurant booking service CatchTable)

> Summary: Name, phone, visit count and grade of customers on marketing lists; scale undisclosed. Store admin password brute-forced, then customer list downloaded.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-CATCHTABLE |
| Target | Wad (와드) (restaurant booking service CatchTable) |
| Category | Domestic |
| Occurred | 12.19 |
| Disclosed | 12.22 |
| Type | Password brute force |
| Damage | Name, phone, visit count and grade of customers on marketing lists; scale undisclosed |
| Cause | Store admin password brute-forced, then customer list downloaded |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.19: At night there was an unauthorized login to a store admin account. [Reported]
- 12.22: Customers were notified. No leak of passwords or payment data was confirmed. [Reported]

## 2. Attack Techniques

- The attacker guessed a store admin password by brute force and downloaded the customer list from the marketing message service. [Reported] ([ETNews report (2026.12.22)](https://www.etnews.com/20261222000434))
- The company added a login attempt limit after the incident. [Reported] ([ETNews report (2026.12.22)](https://www.etnews.com/20261222000434))
- Where we looked: ETNews report.

## 3. Prevention Checkpoints

- **Store admin accounts:** Limit login attempts and require MFA.
- **List downloads:** Require extra authentication and alerts for customer list downloads.

## References

- ETNews report (2026.12.22): https://www.etnews.com/20261222000434

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
