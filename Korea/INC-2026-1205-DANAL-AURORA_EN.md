# [Incident Record] Danal Entertainment (다날엔터테인먼트) (music distribution platform Aurora, 오로라)

> Summary: Resident registration numbers, bank account numbers, addresses, etc. of 2,625 members. Exploitation of a security vulnerability in member login processing.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1205-DANAL-AURORA |
| Target | Danal Entertainment (music distribution platform Aurora) |
| Category | Domestic |
| Occurred | 11.29 |
| Disclosed | 12.5 |
| Type | Login processing vulnerability |
| Damage | Resident registration numbers, bank account numbers, addresses, etc. of 2,625 members |
| Cause | Exploitation of a security vulnerability in member login processing |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.29: An external attacker exploited a security vulnerability in member login processing to access member information. [Reported]
- 11.30: The company confirmed the leak, fully blocked external access, and then fixed the vulnerability. [Reported]
- 12.5: The leak of 2,625 members' names, resident registration numbers, emails, addresses, phone numbers, account holder names, bank account numbers, business information, etc. (varying by member) and reports to the relevant authorities were reported. [Reported]

## 2. Attack Techniques

- Member information was leaked through external access exploiting a security vulnerability in member login processing. The specifics of the vulnerability were not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Danal Entertainment music platform 'Aurora' hacked, personal information of 2,625 members leaked… including resident registration numbers and bank account numbers (2026.12.5)](https://www.dailysecu.com/news/articleView.html?idxno=209979))

## 3. Prevention Checkpoints

- **Login and session processing:** Decide authentication results only on the server side, and enforce identity checks on the member information lookup API after login.
- **Abnormal query detection:** Detect and block lookups of many members' information from a single session/IP.
- **Settlement data:** Encrypt resident registration numbers and bank account numbers separately, and mask them in screens and API responses.

## References

- Dailysecu, [Exclusive] Danal Entertainment music platform 'Aurora' hacked, personal information of 2,625 members leaked… including resident registration numbers and bank account numbers (2026.12.5): https://www.dailysecu.com/news/articleView.html?idxno=209979

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
