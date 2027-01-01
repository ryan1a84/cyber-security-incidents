# [Incident Record] Letuin Edu (렛유인에듀) (STEM job training platform Letuin)

> Summary: Names, IDs, mobile numbers of some members; emails under investigation; scale undisclosed. Weak permission checks on the member management function.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-LETUIN |
| Target | Letuin Edu (렛유인에듀) (STEM job training platform Letuin) |
| Category | Domestic |
| Occurred | 12.28 |
| Disclosed | 12.29 |
| Type | Web service intrusion |
| Damage | Names, IDs, mobile numbers of some members; emails under investigation; scale undisclosed |
| Cause | Weak permission checks on the member management function |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.28, about 09:00: An outsider accessed the website. A member list left around 11:00. [Official]
- 12.29: Reported to KISA, and also to the PIPC. A notice followed on 12.30. [Official]
- It partners with student groups at 8 universities. The number of affected members is undisclosed. [Reported]

## 2. Attack Techniques

- The member management function did not check access rights properly. The company isolated malicious files and changed login keys and server/DB credentials. [Official] ([Letuin, Notice and apology on data leak (2026.12.30)](https://www.letuin.com/support/Notice/view?no=164))
- The detailed path and flaw type are undisclosed. [Reported] ([DailySecu, Letuin hacked (2026.12.31)](https://www.dailysecu.com/news/articleView.html?idxno=210611))
- Where we looked: Letuin notice, DailySecu.

## 3. Prevention Checkpoints

- **Admin functions:** Check admin rights on the server for every member list or download request.
- **Job seekers:** Beware of text links posing as hiring or interview notices.

## References

- Letuin, Notice and apology on data leak (2026.12.30): https://www.letuin.com/support/Notice/view?no=164
- DailySecu, Letuin hacked (2026.12.31): https://www.dailysecu.com/news/articleView.html?idxno=210611

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
