# [Incident Record] Mobirix (모비릭스)

> Summary: Employees' names and company emails, game users' identifiers; scale undisclosed. Unauthorized system access with a leaked access key; how the key leaked is undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-MOBIRIX |
| Target | Mobirix |
| Category | Domestic Game |
| Occurred | Around 12.8 |
| Disclosed | 12.18 |
| Type | Access key abuse |
| Damage | Employees' names and company emails, game users' identifiers; scale undisclosed |
| Cause | Unauthorized system access with a leaked access key; how the key leaked is undisclosed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-18 |

## 1. Incident Overview

- Around 12.8: An outsider gained unauthorized access to company systems. [Reported]
- 12.18: The company announced in a website notice the leak of employees' names and company emails and game users' identifiers. The number of affected people was not disclosed. [Reported]
- 12.18: The notice does not confirm whether game accounts were taken over or payment information leaked. [Reported]

## 2. Attack Techniques

- A leaked access key appears to have been used for the unauthorized access. How the key leaked and the initial intrusion path were not explained. [Reported] ([Dailysecu (데일리시큐), Game company Mobirix hacked… personal data of employees and game users leaked (2026.12.18)](https://www.dailysecu.com/news/articleView.html?idxno=210334))
- The company stopped using the leaked access key and shut down the affected system. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210334))
- Where we looked: Dailysecu report.

## 3. Prevention Checkpoints

- **Access key management:** Scan source code, build settings and clients for leftover access keys, and give keys expiry and least privilege.
- **Key usage monitoring:** Log call locations and volume per key to catch unusual use.
- **Game user identifiers:** If identifiers leak, reissue account-linking tokens and watch for abnormal logins.

## References

- Dailysecu, Game company Mobirix hacked… personal data of employees and game users leaked (2026.12.18): https://www.dailysecu.com/news/articleView.html?idxno=210334

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
