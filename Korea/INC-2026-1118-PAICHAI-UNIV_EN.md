# [Incident Record] Pai Chai University (배재대학교) (LMS, academic system, groupware)

> Summary: Student and staff data; 12,050 mail account applications in the re-intrusion. Re-intrusion via vulnerable groupware/academic system features not blocked in the first response.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1118-PAICHAI-UNIV |
| Target | Pai Chai University (LMS, academic system, groupware) |
| Category | Domestic |
| Occurred | 11.16 |
| Disclosed | 11.18 |
| Type | Web vulnerability (re-intrusion) |
| Damage | Student and staff data; 12,050 mail account applications in the re-intrusion |
| Cause | Re-intrusion via vulnerable groupware/academic system features not blocked in the first response |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.16: From 9 a.m. to 11:12 p.m., an external attack leaked student and staff data from the learning management system (LMS) and the linked academic system. The university said the LMS data included student/employee numbers, names, emails, affiliations and last access dates, and the academic system data included user IDs, encrypted passwords, dates of birth, etc., with unique identifiers excluded. [Reported]
- 11.18: It posted a leak notice and apology on its website and reported to the PIPC and KISA. It isolated the two affected systems from the external network, made portal two-factor authentication mandatory (from 11.17) and reset all passwords. It did not disclose the number of affected people. [Reported]
- 11.21: The same attacker re-entered the academic/administrative servers through another path not blocked in the first response and took 12,050 mail account application records (student number, name, affiliation, email, mobile phone number). [Reported]
- 11.24: It announced the re-intrusion and said it blocked the vulnerable groupware/academic system features used in it. [Official]

## 2. Attack Techniques

- For the first intrusion (11.16), the intrusion path, the first system breached and the exfiltration method have not been disclosed, and any link to recent breaches of university research administration systems (rERP) has not been confirmed. [Reported] ([Dailysecu, Pai Chai University hack leaks student and staff personal data… LMS and academic system hit simultaneously (2026.11.19)](https://www.dailysecu.com/news/articleView.html?idxno=209626))
- The second intrusion (11.21) was the same attacker re-entering the academic/administrative servers using vulnerable features of the groupware/academic system; the university confirmed this by analyzing all access records, including the first period, with an external firm. [Reported] ([Boannews (보안뉴스), Pai Chai University hit twice by the same hacker... 12,050 mail account application records leaked (2026.11.25)](https://www.boannews.com/news/articleView.html?idxno=147529))

## 3. Prevention Checkpoints

- **Groupware/academic system:** Inventory all externally exposed features like the vulnerable feature used in the re-intrusion, block unused features, and review authentication/authorization checks on the rest.
- **Incident response:** Resume service only after completing a full analysis of access records and checks for web shells and additional paths during the first incident, to prevent re-intrusion by the same attacker.
- **Damage reduction:** Set retention periods for completed application data, such as mail account applications, and destroy it.

## References

- ZDNet Korea (지디넷코리아), Pai Chai University personal data leaked in LMS/academic system hack (2026.11.19): https://zdnet.co.kr/view/?no=20261119155401
- Dailysecu, Pai Chai University hack leaks student and staff personal data… LMS and academic system hit simultaneously (2026.11.19): https://www.dailysecu.com/news/articleView.html?idxno=209626
- Boannews, Pai Chai University hit twice by the same hacker... 12,050 mail account application records leaked (2026.11.25): https://www.boannews.com/news/articleView.html?idxno=147529

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
