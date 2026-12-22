# [Incident Record] Xinics (자이닉스) (content management system, PUTS e-classroom)

> Summary: PUTS users' names, IDs and emails; scale undisclosed. Access via a CMS software vulnerability, then copy of DB exfiltrated.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-XINICS-CMS |
| Target | Xinics (content management system, Presbyterian University and Theological Seminary e-classroom) |
| Category | Domestic |
| Occurred | 11.16~12.2 |
| Disclosed | 12.16 |
| Type | Exploitation of solution vulnerability |
| Damage | PUTS users' names, IDs and emails; scale undisclosed |
| Cause | Access via a CMS software vulnerability, then copy of DB exfiltrated |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-19 |

## 1. Incident Overview

- 11.16~12.2: An external attacker accessed the CMS of education solution vendor Xinics through a software vulnerability and exfiltrated a copy of the database. [Reported]
- 12.11: The breach was confirmed, and by 12.12 Xinics revoked the attacker's access and closed the path. [Reported]
- 12.16: Presbyterian University and Theological Seminary (장로회신학대학교) posted a notice on the e-classroom CMS leak. The items are name, ID and email; the CMS stored no passwords and is separate from the academic system and LMS. [Official/Reported]

## 2. Attack Techniques

- The sequence was CMS software vulnerability exploitation → unauthorized access → exfiltration of a DB copy. The vulnerability type and CVE were not disclosed. [Reported] ([Dailysecu, Xinics content management system hacked… Presbyterian University and Theological Seminary personal data leaked (2026.12.18)](https://www.dailysecu.com/news/articleView.html?idxno=210354))
- The attack lasted about 2 weeks, and it took 9 more days after it ended to notice. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210354))
- Whether other universities and institutions using the same CMS were affected is not confirmed. [Reported]

## 3. Prevention Checkpoints

- **Solution patching:** Universities and institutions using the Xinics CMS should confirm the security update is applied. (based on inferred path)
- **Detection:** Alert on bulk dumps of the CMS DB and outbound transfers.
- **Damage reduction:** Keep only the member data the CMS truly needs for content management.

## References

- Dailysecu (데일리시큐), Xinics content management system hacked… Presbyterian University and Theological Seminary personal data leaked (2026.12.18): https://www.dailysecu.com/news/articleView.html?idxno=210354

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
