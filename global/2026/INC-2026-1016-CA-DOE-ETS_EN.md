# [Incident Record] California Department of Education (outsourced testing provider ETS, USA)

> Summary: A single stolen account was used to access the SFTP of ETS, the state assessment contractor, and copy millions of student records.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1016-CA-DOE-ETS |
| Target | California Department of Education (outsourced testing provider ETS, USA) |
| Category | Overseas |
| Occurred | 5.22 |
| Disclosed | 10.16 |
| Type | Data leak |
| Damage | Enrollment and disability data of all students in the last 3 school years copied |
| Cause | Login to the outsourced processor ETS's SFTP site with a stolen account |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The California Department of Education (CDE) announced that student records were copied from the file transfer site of ETS, which runs the state assessments, and began notifying students on October 16 [Official].
- Records of all students enrolled in the last 3 school years and some transfer students going back to 2006 are affected. Students enrolled in 2025–26 alone exceed 5.7 million [Reported].
- Names, dates of birth, addresses, student IDs, race, native language, disability, 504 accommodation status, test results and more were included; Social Security numbers and guardian information were not [Official].

## 2. Attack Techniques

- A single stolen account was used to log in to the ETS SFTP site and copy student files. [Official] ([SecurityWeek, One Compromised Login Exposed Millions of California Students' Records (2026.10)](https://securityweek.com/one-compromised-login-exposed-millions-of-california-students-records))
- Access continued from May 22 to September 18, and ETS only discovered the abnormal activity on September 25. [Official] ([SecurityWeek, One Compromised Login Exposed Millions of California Students' Records (2026.10)](https://securityweek.com/one-compromised-login-exposed-millions-of-california-students-records))
- How the account was stolen and whether MFA was applied were not disclosed. [Reported] ([SecurityWeek, One Compromised Login Exposed Millions of California Students' Records (2026.10)](https://securityweek.com/one-compromised-login-exposed-millions-of-california-students-records))

## 3. Prevention Checkpoints

- **Outsourced processor file transfer:** Require MFA and IP restrictions on outsourced processors' SFTP accounts by contract, and eliminate shared and long-lived accounts.
- **Catching it earlier:** To stop access lasting nearly 4 months, tie anomalies in download volume and access location on the file transfer site to alerts.
- **Data minimization:** Do not pass disability and race data not needed for test processing to the outsourced processor, or shorten its retention period.

## References

- SecurityWeek, One Compromised Login Exposed Millions of California Students' Records (2026.10): https://securityweek.com/one-compromised-login-exposed-millions-of-california-students-records

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
