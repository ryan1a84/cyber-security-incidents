# [Incident Record] Busan Infrastructure Corporation (BISCO, 부산시설공단) (Legacy parking information system for public parking lots)

> Summary: Concern over leak of names, vehicle numbers and mobile phone numbers of about 22,000 people. Malware infection of the legacy parking information system server; infection path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-BUSAN-BISCO-PARKING |
| Target | Busan Infrastructure Corporation (Legacy parking information system for public parking lots) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.7 |
| Type | Malware infection |
| Damage | Concern over leak of names, vehicle numbers and mobile phone numbers of about 22,000 people |
| Cause | Malware infection of the legacy parking information system server; infection path under investigation |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.7: It was reported that the legacy parking information system server for public parking lots was infected with malware, raising concern over the leak of names, vehicle numbers and mobile phone numbers of about 22,000 users. About 60 credit card numbers collected about 10 years ago were also on the server. [Reported]
- 12.7: The corporation cut off the server and reported to KISA, and is investigating whether data was actually leaked and how the infection occurred. [Reported]

## 2. Attack Techniques

- The legacy parking information system server was infected with malware, and the infection path and whether data was actually leaked were reported to be under investigation. [Reported] ([KNN, Concern over personal data leak of 20,000-plus people at Busan Infrastructure Corporation (2026.12.7)](https://news.knn.co.kr/news/article/195439))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: KNN; SBS Biz (unrelated, about a Goyang case)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check the external access paths and remote management accounts of legacy systems due for replacement, and immediately destroy unused data such as old card numbers.

## References

- KNN, Concern over personal data leak of 20,000-plus people at Busan Infrastructure Corporation (2026.12.7): https://news.knn.co.kr/news/article/195439

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
