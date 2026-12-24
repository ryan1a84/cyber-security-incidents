# [Incident Record] Buread (뷰리드) (Makangs)

> Summary: Mobile numbers and emails of some members; scale undisclosed. Access limit on a server log viewer bypassed; log files with member data leaked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-BUREAD-MAKANGS |
| Target | Buread (뷰리드) (Makangs) |
| Category | Domestic |
| Occurred | 11.26 |
| Disclosed | 12.22 |
| Type | Bypass of log viewer access limit |
| Damage | Mobile numbers and emails of some members; scale undisclosed |
| Cause | Access limit on a server log viewer bypassed; log files with member data leaked |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 11.26: Log files leaked from 3:40 a.m. to 12:43 p.m. The company noticed at 4:18 p.m. and closed the route at 5:47 p.m. [Reported]
- 12.22: The notice was reported. IDs and passwords were said not to have leaked. [Reported]

## 2. Attack Techniques

- The attacker bypassed the access limit on the server log viewer. The company removed the feature from production. [Reported] ([NBNTV (내외경제TV), Buread Makangs leak: numbers and emails exposed in log files (2026.12.22)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029472))
- Where we looked: NBNTV (내외경제TV).

## 3. Prevention Checkpoints

- **Log viewer:** Do not keep web log viewers on production servers.
- **Log contents:** Mask phone numbers and emails before logging.

## References

- NBNTV (내외경제TV), Buread Makangs leak: numbers and emails exposed in log files (2026.12.22): https://www.nbntv.co.kr/news/articleView.html?idxno=4029472

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
