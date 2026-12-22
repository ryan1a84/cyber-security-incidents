# [Incident Record] POSTECH (포항공과대학교) (Research Equipment Support Portal, IT Service Portal, University Integrated Portal)

> Summary: Cumulative 45,529 records, including unified IDs and encrypted passwords. Administrator privileges obtained by exploiting a portal security vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1119-POSTECH |
| Target | POSTECH (Research Equipment Support Portal, IT Service Portal, University Integrated Portal) |
| Category | Domestic |
| Occurred | 11.13 |
| Disclosed | 11.19 |
| Type | Web vulnerability (administrator privilege takeover) |
| Damage | Cumulative 45,529 records, including unified IDs and encrypted passwords |
| Cause | Administrator privileges obtained by exploiting a portal security vulnerability |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.13: From 0:30 to 3:30, the attacker obtained administrator privileges through vulnerabilities in the Research Equipment Support Portal and IT Service Portal and looked up personal data. At 23:20 the same day, a report came in about an illegal mining program on a lab GPU server. [Reported]
- 11.18: While analyzing the cause, the university found traces of intrusion on the 16th and signs of a personal data leak on the morning of the 18th, and at 5 p.m. forced a password change for all unified accounts. [Reported]
- 11.19: The university announced the leak of 19,500 records from the Research Equipment Support Portal (unified IDs and encrypted passwords) and 478 records from the IT Service Portal (unified IDs, email addresses, affiliations). [Reported]
- 11.20: A full review found an additional 25,551 records leaked from the University Integrated Portal (names, email addresses, departments, positions, extension numbers), and a second notice was issued, bringing the cumulative total to 45,529 records. The university explained that no unique identification information was leaked. [Reported]

## 2. Attack Techniques

- The attacker exploited a security vulnerability in the Research Equipment Support Portal and IT Service Portal to obtain administrator privileges; the specific vulnerability was not disclosed. [Reported] ([Dailysecu (데일리시큐), POSTECH hack leaks 19,978 personal data records… illegal mining program found on lab GPU server (2026.11.20)](https://www.dailysecu.com/news/articleView.html?idxno=209629))
- An illegal mining program was found on a lab GPU server, and the portal compromise was discovered while analyzing the cause; whether it was the same attacker has not been confirmed. [Reported] ([Dailysecu, POSTECH hack leaks 19,978 personal data records… illegal mining program found on lab GPU server (2026.11.20)](https://www.dailysecu.com/news/articleView.html?idxno=209629))
- The university disconnected the compromised systems from the external network, blocked the attack IPs, and reported to the PIPC and the Ministry of Education. [Reported] ([Dailysecu, [Exclusive] POSTECH hacking damage widens… 25,551 more personal data records leaked, 45,529 in total (2026.11.22)](https://www.dailysecu.com/news/articleView.html?idxno=209655))

## 3. Prevention Checkpoints

- **Portals:** Restrict the admin functions of the research equipment and IT service portals to the campus network and designated IPs, and check the privilege-granting logic for vulnerabilities. (based on inferred path)
- **Detection:** Add abnormal resource use on research equipment such as GPU servers and administrator privilege changes to security monitoring to catch it earlier.
- **Reducing damage:** Since multiple portals are tied to a single unified account, apply two-factor authentication to the unified account in addition to forced password changes.

## References

- Dailysecu, POSTECH hack leaks 19,978 personal data records… illegal mining program found on lab GPU server (2026.11.20): https://www.dailysecu.com/news/articleView.html?idxno=209629
- Dailysecu, [Exclusive] POSTECH hacking damage widens… 25,551 more personal data records leaked, 45,529 in total (2026.11.22): https://www.dailysecu.com/news/articleView.html?idxno=209655

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
