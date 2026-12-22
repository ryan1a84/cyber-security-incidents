# [Incident Record] Busan University of Foreign Studies (부산외국어대학교) (Lifelong Education Center work PC)

> Summary: Possible leak of trainees' resident registration numbers, account numbers, etc. Suspected malware infection of a Lifelong Education Center work PC.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-BUFS |
| Target | Busan University of Foreign Studies (Lifelong Education Center work PC) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.9 |
| Type | Malware infection |
| Damage | Possible leak of trainees' resident registration numbers, account numbers, etc. |
| Cause | Suspected malware infection of a Lifelong Education Center work PC |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.9: The university found traces of suspected malware infection on a Lifelong Education Center work PC and said names, dates of birth, phone numbers, resident registration numbers, and account numbers of participants in private security training etc. may have leaked. [Reported]
- 11.9: Scale and facts are under investigation; it was reported that Pukyong National University also had a similar suspected infection case. [Reported]

## 2. Attack Techniques

- Traces of suspected malware infection were found on a Lifelong Education Center work PC; how it was infected has not been confirmed. [Reported] ([KNN, Busan University of Foreign Studies malware infection raises personal data leak concerns (2026.11.9)](https://news.knn.co.kr/news/article/194219))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: KNN; Dailysecu (데일리시큐) search (original not obtained)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Deploy EDR on work PCs handling resident registration and account numbers, and move personal data files to a server instead of accumulating them on PCs.
- **Reducing damage:** Encrypt files containing resident registration numbers and delete trainee data past its retention period.

## References

- KNN, Busan University of Foreign Studies malware infection raises personal data leak concerns (2026.11.9): https://news.knn.co.kr/news/article/194219

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
