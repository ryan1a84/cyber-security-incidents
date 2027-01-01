# [Incident Record] U1 University (유원대학교) (learning management system)

> Summary: LMS ID, staff/student number, name and mobile; scale undisclosed. Illegal outside access through an LMS flaw.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-U1-UNIV-LMS |
| Target | U1 University (유원대학교) (learning management system) |
| Category | Domestic |
| Occurred | 11.24 |
| Disclosed | 12.18 |
| Type | System flaw exploited |
| Damage | LMS ID, staff/student number, name and mobile; scale undisclosed |
| Cause | Illegal outside access through an LMS flaw |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 11.24: An outsider got in through an LMS flaw. [Reported]
- 12.8: The university noticed and stopped the service. Actual viewing was confirmed on 12.16 and an apology posted on 12.18. There are 19 users who cannot be identified. [Reported]
- The outage fell in the exam period, and some exams moved to 12.15. [Reported]

## 2. Attack Techniques

- An LMS flaw was used. The flaw type is undisclosed. [Reported] ([GlobalE (글로벌E) report (2026.12.19)](https://www.globale.co.kr/news/articleView.html?idxno=42352))
- Where we looked: GlobalE (글로벌E) report.

## 3. Prevention Checkpoints

- **LMS:** Check LMS and plugin versions and apply the latest patches. (based on inferred path)
- **Detection:** It took two weeks to notice. Set alerts for bulk lookups.

## References

- GlobalE (글로벌E) report (2026.12.19): https://www.globale.co.kr/news/articleView.html?idxno=42352

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
