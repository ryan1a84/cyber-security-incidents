# [Incident Record] Inswave (인스웨이브) (official website inquiry form)

> Summary: Name, company, phone, email and inquiry of people who wrote in from 2016 to 2026.11; scale undisclosed. Inquiry list viewed through a flaw in the website admin function.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-INSWAVE-HOMEPAGE |
| Target | Inswave (인스웨이브) (official website inquiry form) |
| Category | Domestic |
| Occurred | 10.10–11.07 |
| Disclosed | 12.21 |
| Type | Admin function flaw |
| Damage | Name, company, phone, email and inquiry of people who wrote in from 2016 to 2026.11; scale undisclosed |
| Cause | Inquiry list viewed through a flaw in the website admin function |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 10.10–11.7: An outsider viewed the inquiry list. [Official]
- 12.18: The leak was confirmed and the function closed. The notice came on 12.21. The flaw differs from the support site leak (INC-2026-1218-INSWAVE-WTECH). [Official]

## 2. Attack Techniques

- The outsider used a flaw in the website admin function to view the inquiry list. [Official] ([Inswave notice (2026.12.21)](https://www.inswave.com/cm/html/privacyNotice20261221.html))
- Where we looked: Inswave notice.

## 3. Prevention Checkpoints

- **Admin functions:** Keep website admin functions off the internet and check authorization on every call.
- **Inquiry records:** Delete answered inquiries on a schedule. About ten years of records remained.

## References

- Inswave notice (2026.12.21): https://www.inswave.com/cm/html/privacyNotice20261221.html

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
