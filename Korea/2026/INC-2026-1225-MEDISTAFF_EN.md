# [Incident Record] MediStaff (메디스태프) (community for doctors and medical students)

> Summary: 64,984 or more: emails and birth dates, plus encrypted names, phone and license numbers. System flaw used to reach some accounts, then member data bulk-queried.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-MEDISTAFF |
| Target | MediStaff (메디스태프) (community for doctors and medical students) |
| Category | Domestic |
| Occurred | 12.23 |
| Disclosed | 12.25 |
| Type | Vulnerability exploitation |
| Damage | 64,984 or more: emails and birth dates, plus encrypted names, phone and license numbers |
| Cause | System flaw used to reach some accounts, then member data bulk-queried |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.23: Some member accounts were reached through a flaw. [Reported]
- 12.24, 04:23 to 07:43: Member data was bulk-queried. The company noticed about 05:13 and stopped the app server about 07:44. [Reported]
- A notice came on 12.25. 537 names and 46 phone numbers were not encrypted. [Reported]
- Passwords, post author data and chat content did not leak. [Reported]

## 2. Attack Techniques

- A system flaw was exploited. Its type is undisclosed. [Reported] ([Leaked Today, MediStaff leak summary (2026.12.28, citing the company notice and Doctors’ Times)](https://leakedtoday.com/breach/medistaff-2026-12/))
- The company closed the path and replaced all app login values. [Reported] ([Leaked Today, MediStaff leak summary (2026.12.28, citing the company notice and Doctors’ Times)](https://leakedtoday.com/breach/medistaff-2026-12/))
- Where we looked: Leaked Today summary (citing the company notice and Doctors’ Times). Neither original would open.

## 3. Prevention Checkpoints

- **Member lookup APIs:** Test whether one account can fetch other members’ data, and cap query volume.
- **Automatic cut-off:** When bulk queries are detected, end the session before a person reviews it.

## References

- Leaked Today, MediStaff leak summary (2026.12.28, citing the company notice and Doctors’ Times): https://leakedtoday.com/breach/medistaff-2026-12/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
