# [Incident Record] Far East University (극동대학교) (student competency enhancement system)

> Summary: Signs of leak of student/employee IDs, encrypted passwords, contact details, etc.; number of people undisclosed. Unauthorized file uploaded via a system vulnerability, then a user list file created.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1209-KDU-UNIV |
| Target | Far East University (student competency enhancement system) |
| Category | Domestic |
| Occurred | 11.22 |
| Disclosed | 12.9 |
| Type | File upload vulnerability |
| Damage | Signs of leak of student/employee IDs, encrypted passwords, contact details, etc.; number of people undisclosed |
| Cause | Unauthorized file uploaded via a system vulnerability, then a user list file created |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 11.22: An external attacker uploaded an unauthorized file through a vulnerability in the student competency enhancement system and created a user list file. [Reported]
- 12.8: This was discovered during a self-inspection following a Ministry of Education security hardening recommendation. [Reported]
- 12.9: The university posted an apology and notice on its website disclosing signs of a leak of user IDs (student/employee numbers), encrypted passwords, names, departments, emails, mobile numbers and user type. Whether the data was downloaded externally and the number of people were not confirmed; it was reported to the Ministry of Education Cyber Safety Center. [Reported]
- 12.24: Signs of a leak were also found in the admissions system and dormitory website. See the separate record INC-2026-1224-KDU-ADMISSION. [Reported]

## 2. Attack Techniques

- A system security vulnerability was exploited to upload an unauthorized file, which was used to create a user list file. The specific vulnerability was not confirmed. [Reported] ([Dailysecu (데일리시큐), Far East University hacked… signs of personal data leak from student competency enhancement system confirmed (2026.12.10)](https://www.dailysecu.com/news/articleView.html?idxno=210117))
- The university removed the unauthorized file and patched the source code vulnerability. [Reported] ([Dailysecu, Far East University hacked… signs of personal data leak from student competency enhancement system confirmed (2026.12.10)](https://www.dailysecu.com/news/articleView.html?idxno=210117))

## 3. Prevention Checkpoints

- **Student competency enhancement system:** Apply server-side extension and execute-permission validation to the file upload function, and also check on-campus web systems using the same solution.
- **Detection:** Use alerts on new file creation in web directories and web shell detection to cut the detection time, which took over two weeks.
- **Accounts:** Force student and staff password changes and warn of the risk of reusing integrated login accounts.

## References

- Dailysecu, Far East University hacked… signs of personal data leak from student competency enhancement system confirmed (2026.12.10): https://www.dailysecu.com/news/articleView.html?idxno=210117

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
