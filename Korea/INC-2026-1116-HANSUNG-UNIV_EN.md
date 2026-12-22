# [Incident Record] Hansung University (한성대학교) (integrated information system, webmail)

> Summary: About 25,000 webmail accounts, including encrypted passwords. Unauthorized access to the integrated information system server; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-HANSUNG-UNIV |
| Target | Hansung University (integrated information system, webmail) |
| Category | Domestic |
| Occurred | 11.16 |
| Disclosed | 11.16 |
| Type | Server breach |
| Damage | About 25,000 webmail accounts, including encrypted passwords |
| Cause | Unauthorized access to the integrated information system server; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.16: For about 2 hours from 0:55 to 2:55, an external attacker illegally accessed the integrated information system server and extracted webmail account information. [Official]
- 11.16: The university suspended the service, blocked the attacker's access, restored the system and resumed service at 16:25, and reported to the Ministry of Education Cyber Safety Center and KISA. [Official]
- 11.16: Most members' accounts (about 25,000) were affected, including names, student/employee numbers, webmail addresses, departments, encrypted passwords, login IPs and history, and identity verification records. The university said resident registration numbers, mobile numbers and account numbers were not included. [Official]
- 11.17: It was reported that the vulnerability used for initial intrusion and the attacker had not been identified. [Reported]

## 2. Attack Techniques

- An external attacker illegally accessed the integrated information system server and extracted information from where webmail account information was stored. [Official] ([Hansung University, Notice of personal data leak and apology (2026.11.16)](https://www.hansung.ac.kr/bbs/hansung/2127/226103/artclView.do))
- The university reset all webmail connection credentials and blocked logins with existing passwords, and asked members to change passwords, enable Google account two-step verification and check auto-forwarding settings. [Official] ([Hansung University, Notice of personal data leak and apology (2026.11.16)](https://www.hansung.ac.kr/bbs/hansung/2127/226103/artclView.do))
- The security vulnerability used for initial intrusion and the attacker's identity have not been identified. [Reported] ([Dailysecu (데일리시큐), Hansung University hack leaks 25,000 webmail accounts… even encrypted passwords exposed (2026.11.17)](https://www.dailysecu.com/news/articleView.html?idxno=209558))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Hansung University website notice; Dailysecu; web search (no reports on intrusion path)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Re-examine web access and management access logs of the integrated information system server to identify the intrusion point (web vulnerability or account takeover), and store webmail account information separately from business system servers.
- **Cause undisclosed:** Since encrypted passwords were leaked, mandate password resets and two-step verification for all members, and detect creation of mail auto-forwarding rules.

## References

- Hansung University, Notice of personal data leak and apology (2026.11.16): https://www.hansung.ac.kr/bbs/hansung/2127/226103/artclView.do
- Dailysecu, Hansung University hack leaks 25,000 webmail accounts… even encrypted passwords exposed (2026.11.17): https://www.dailysecu.com/news/articleView.html?idxno=209558

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
