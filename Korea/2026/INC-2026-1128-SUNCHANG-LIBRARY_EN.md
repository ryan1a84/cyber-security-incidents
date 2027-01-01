# [Incident Record] Sunchang County (county library management system)

> Summary: 7,000+ user records with names, dates of birth, contact numbers, emails and addresses. Library management system hacked (intrusion path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1128-SUNCHANG-LIBRARY |
| Target | Sunchang County (순창군) (county library management system) |
| Category | Domestic |
| Occurred | 11.25 |
| Disclosed | 11.28 |
| Type | Web hacking / website defacement |
| Damage | 7,000+ user records with names, dates of birth, contact numbers, emails and addresses |
| Cause | Library management system hacked (intrusion path undisclosed) |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.25: The Sunchang County Library's library management system was hacked. [Reported]
- 11.28: The leak of 7,000+ personal data records including users' names, dates of birth, contact numbers, emails and addresses became known. [Reported]
- 11.29: It was reported that the defaced website showed the text 'Hacked by KRRK' and a Telegram channel address, and that the county was blocking the access path and retrieving/deleting the leaked data. [Reported]

## 2. Attack Techniques

- The defaced website showed the text 'Hacked by KRRK' and the address of a Telegram channel 'No KR No FUN'. The attacker's identity and whether it is the same group as those claiming attacks on other educational institutions have not been determined. [Reported] ([Dailysecu (데일리시큐), Sunchang County Library hacked… 7,000+ personal data records leaked; how will 'retrieval and deletion' be verified? (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209831))
- The intrusion path and exploited vulnerability were not disclosed. [Reported] ([Dailysecu, Sunchang County Library hacked… 7,000+ personal data records leaked; how will 'retrieval and deletion' be verified? (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209831))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu original article (specified URL)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Run vendor-level vulnerability and admin account checks together with other public libraries using the same library management system.
- **Cause undisclosed:** Set up website file tampering detection and alerts for bulk queries of the user DB to catch it before defacement.

## References

- Dailysecu, Sunchang County Library hacked… 7,000+ personal data records leaked; how will 'retrieval and deletion' be verified? (2026.11.29): https://www.dailysecu.com/news/articleView.html?idxno=209831

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
