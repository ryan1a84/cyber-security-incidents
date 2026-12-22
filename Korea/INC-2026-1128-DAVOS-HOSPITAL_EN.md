# [Incident Record] Davos Hospital (다보스병원) (website and staff IT server)

> Summary: Website users' names, IDs, encrypted passwords and contact details; scale undisclosed. An outsider illegally accessed the IT server and viewed/extracted user data; intrusion path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1128-DAVOS-HOSPITAL |
| Target | Davos Hospital (website and staff IT server) |
| Category | Domestic |
| Occurred | 11.22 |
| Disclosed | 11.28 |
| Type | Server breach |
| Damage | Website users' names, IDs, encrypted passwords and contact details; scale undisclosed |
| Cause | An outsider illegally accessed the IT server and viewed/extracted user data; intrusion path under investigation |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.22: From this day through the 26th, there are signs that an outsider illegally accessed the hospital's IT server and viewed/extracted website user data. [Reported]
- 11.27: The hospital identified the abnormal activity, disconnected the server from the network, blocked the external access path and preserved records. [Reported]
- 11.28: A hospital notice disclosed the possible leak (names, user IDs, encrypted passwords, emails, mobile numbers) and stated it had reported to the PIPC, KISA and the police. Medical and test records are not among the possibly leaked items, and the actual number affected is under investigation. [Reported]

## 2. Attack Techniques

- Only signs that an outsider illegally accessed the IT server for staff and business partners and viewed/extracted user data were disclosed; the cause of the intrusion is under investigation with a specialist organization. [Reported] ([Dailysecu (데일리시큐), Yongin Davos Hospital IT system hacked… signs of user personal data viewed and extracted... authorities investigating (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209823))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu listing (Davos)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review access paths and accounts for the externally reachable hospital IT server and website management functions, and set rules to detect bulk lookups of the user DB.
- **Cause undisclosed:** Since website passwords may have been leaked too, prompt users to reset passwords and warn of the risk of reusing the same password.

## References

- Dailysecu, Yongin Davos Hospital IT system hacked… signs of user personal data viewed and extracted... authorities investigating (2026.11.29): https://www.dailysecu.com/news/articleView.html?idxno=209823

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
