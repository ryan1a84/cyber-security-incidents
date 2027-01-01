# [Incident Record] Korea Science Academy of KAIST (한국과학영재학교) (academic system and campus messenger)

> Summary: Grades for some courses leaked, teachers' work emails viewed. SQL injection in the academic system and abuse of teacher accounts with initial passwords.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-KSA-ACADEMIC |
| Target | Korea Science Academy of KAIST (academic system and campus messenger) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.7 |
| Type | SQL injection and account takeover |
| Damage | Grades for some courses leaked, teachers' work emails viewed |
| Cause | SQL injection in the academic system and abuse of teacher accounts with initial passwords |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- August: A first-year student hacked the campus messenger and then exploited server vulnerabilities one after another for about 4 months. [Reported]
- 12.7: The school detected the intrusion and reported it to the Ministry of Science and ICT (MSIT), KAIST, and the Cyber Security Center. [Reported]
- 12.8: Formed a task force and individually notified students whose grades were leaked. No leak of exam papers or admissions data was confirmed. [Reported]

## 2. Attack Techniques

- Teacher accounts were obtained via a SQL injection vulnerability in the academic system. [Reported] ([Segye Ilbo (세계일보), Korea Science Academy of KAIST first-year student hacked academic server for 4 months (2026.12.9)](https://www.segye.com/newsView/20261209505854))
- Teacher accounts (at least 3) still using initial passwords were targeted, and later even an administrator account and password were obtained. [Reported] ([Segye Ilbo, Korea Science Academy of KAIST first-year student hacked academic server for 4 months (2026.12.9)](https://www.segye.com/newsView/20261209505854))
- By altering request values with developer tools, the student switched to other teachers' sessions via the org chart function and viewed work emails (missing server-side authorization checks). [Reported] ([Segye Ilbo, Korea Science Academy of KAIST first-year student hacked academic server for 4 months (2026.12.9)](https://www.segye.com/newsView/20261209505854))
- It was reported that the school also confirmed manipulation of the dormitory outing/overnight-leave system. [Reported] ([Segye Ilbo, Korea Science Academy of KAIST first-year student hacked academic server for 4 months (2026.12.9)](https://www.segye.com/newsView/20261209505854))

## 3. Prevention Checkpoints

- **Academic/groupware operations:** Fix input validation in the academic system (SQL injection) and server-side authorization checks on org chart and session-switching functions, and force bulk change of initial-password accounts and password change at first login.
- **Security monitoring:** Since the intrusion went undetected for 4 months, detect abnormal session switching on teacher/administrator accounts and admin function calls from student IP ranges.
- **Reducing damage:** Separate grades and admissions data into a distinct permission zone and keep viewing logs.

## References

- Segye Ilbo, Korea Science Academy of KAIST first-year student hacked academic server for 4 months (2026.12.9): https://www.segye.com/newsView/20261209505854

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
