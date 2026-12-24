# [Incident Record] Inswave (인스웨이브) (support site W-Tech)

> Summary: Writer name, ID (email), post title and date; scale undisclosed. Inquiry list viewed after entry through a login flaw.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-INSWAVE-WTECH |
| Target | Inswave (인스웨이브) (support site W-Tech) |
| Category | Domestic |
| Occurred | 11.10 |
| Disclosed | 12.18 |
| Type | Login function flaw |
| Damage | Writer name, ID (email), post title and date; scale undisclosed |
| Cause | Inquiry list viewed after entry through a login flaw |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 11.10: About 5 a.m. an outsider got in and viewed the inquiry board list. [Official]
- 12.16: The leak was confirmed and the flaw fixed. People were emailed on 12.18. [Official]

## 2. Attack Techniques

- Entry was through a flaw in the login function. The exact type is undisclosed. [Official] ([Inswave support site notice (2026.12.18)](https://wtech.inswave.kr/cm/html/privacyNotice20261218.html))
- Where we looked: Inswave support site notice.

## 3. Prevention Checkpoints

- **Support sites:** Support posts reveal client environments. Check authorization even for list views.
- **Client companies:** Warn staff not to open attachments in mails posing as Inswave patch notices.

## References

- Inswave support site notice (2026.12.18): https://wtech.inswave.kr/cm/html/privacyNotice20261218.html

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
