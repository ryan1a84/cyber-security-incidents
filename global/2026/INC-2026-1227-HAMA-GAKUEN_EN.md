# [Incident Record] Hama Gakuen (cram school member site My Page, Japan)

> Summary: Up to about 270,000 phone numbers and family relations; about 66,000 include names and login IDs. A flaw in the member site program; type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1227-HAMA-GAKUEN |
| Target | Hama Gakuen (cram school member site My Page, Japan) |
| Category | Overseas |
| Occurred | 12.24 |
| Disclosed | 12.27 |
| Type | Data leak |
| Damage | Up to about 270,000 phone numbers and family relations; about 66,000 include names and login IDs |
| Cause | A flaw in the member site program; type undisclosed |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.24: Outsiders took data from My Page. Suspicious traffic logs revealed it on 12.25. [Official]
- Former students and non-users are included. Some emails, grades and payment records also leaked. [Official]
- My Page was stopped from about 21:00 on 12.26. No passwords, cards, accounts or addresses were included. [Official]

## 2. Attack Techniques

- The school fixed the program flaw used and suspended the abused account. The flaw type is undisclosed. [Official] ([Hama Gakuen, apology for the leak caused by unauthorized access (2026.12.27)](https://www.hamagakuen.co.jp/member/press/press-39837/))
- Where we looked: Hama Gakuen notice.

## 3. Prevention Checkpoints

- **Member site:** Test whether one account can look up other member numbers. (based on the inferred path)
- **Former students:** Delete contacts past their retention period.

## References

- Hama Gakuen, apology for the leak caused by unauthorized access (2026.12.27): https://www.hamagakuen.co.jp/member/press/press-39837/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
