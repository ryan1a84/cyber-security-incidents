# [Incident Record] Institute for Information & Communication Technology Planning & Evaluation (IITP, 정보통신기획평가원) (5 systems incl. personal data access log management system)

> Summary: Some user information of 5 systems leaked/deleted, including passwords and national researcher numbers. Firewall misconfiguration by outsourced maintenance staff left an external port open for about 26 days.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0722-IITP |
| Target | IITP (정보통신기획평가원) (5 systems incl. personal data access log management system) |
| Category | Domestic |
| Occurred | 6.10 |
| Disclosed | 7.22 |
| Type | Intrusion via externally exposed port |
| Damage | Some user information of 5 systems leaked/deleted, including passwords and national researcher numbers |
| Cause | Firewall misconfiguration by outsourced maintenance staff left an external port open for about 26 days |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 6.10: During security hardening work on the personal data access log management system, an external access port was opened and stayed exposed for about 26 days until 7.6, during which abnormal external access continued. [Reported]
- 7.22: The breach of the access log management system was reported as one of a series of public-institution hacks. [Reported]
- 8.6: IITP announced that some user information of 5 systems (e-Support, e-Matching, ITFIND, e-Evaluation System, Loan Management System) was leaked or deleted, and opened a lookup service. Items included name, contact, email, affiliation, address, date of birth, ID, password, national researcher number, career and education; the number of affected people was not disclosed. [Official]
- 9.14: It was reported that the cause was a firewall misconfiguration in which outsourced maintenance staff entered 'allow' for a value that should have been blocked, and that IITP had also had employee job-assignment files leaked by an APT attack in December 2025. [Reported]

## 2. Attack Techniques

- During security hardening work, an external access port was open for about 26 days from 2026.6.10 to 7.6, during which abnormal external access occurred. [Official] ([Digital Today (디지털투데이), IITP personal data leak: external port opened during security work (2026.8.7)](https://www.digitaltoday.co.kr/en/view/90710/iitp-personal-data-leak-external-port-opened-during-security-work))
- The cause was outsourced maintenance staff mistakenly entering 'allow' in the firewall for a value that should have been blocked. [Reported] ([M Economy News (M이코노미뉴스), 'Security hole' IITP hacked again after 7 months... evaluation grade also drops (2026.9.14)](https://www.m-economynews.com/mobile/article.html?no=70720))
- Some data was not only leaked but deleted, and IITP carried out recovery work. [Official] ([Digital Today, IITP personal data leak: external port opened during security work (2026.8.7)](https://www.digitaltoday.co.kr/en/view/90710/iitp-personal-data-leak-external-port-opened-during-security-work))

## 3. Prevention Checkpoints

- **Firewall changes in outsourced work:** Policy changes must require dual review by approvers and confirmation that allow rules are reverted after the work.
- **External exposure checks:** Continuously scan externally visible ports and services to catch unplanned openings the same day.
- **Damage reduction:** Minimize access from the access log system to source data of linked systems, and keep backups separately in case of deletion.

## References

- New Daily (뉴데일리), Article on public-institution hacking (2026.7.22): https://www.newdaily.co.kr/site/data/html/2026/07/22/2026072200038.html
- Digital Today, IITP personal data leak: external port opened during security work (2026.8.7): https://www.digitaltoday.co.kr/en/view/90710/iitp-personal-data-leak-external-port-opened-during-security-work
- M Economy News, 'Security hole' IITP hacked again after 7 months... evaluation grade also drops (2026.9.14): https://www.m-economynews.com/mobile/article.html?no=70720

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
