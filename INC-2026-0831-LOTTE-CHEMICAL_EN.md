# [Incident Record] Lotte Chemical (롯데케미칼) (construction management system ECOMS)

> Summary: Names, IDs and contact details of 15,631 people (employees, former employees, vendor staff). External attack on the construction management system ECOMS (path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0831-LOTTE-CHEMICAL |
| Target | Lotte Chemical (construction management system ECOMS) |
| Category | Domestic |
| Occurred | 8.27 |
| Disclosed | 8.31 |
| Type | Internal system compromise |
| Damage | Names, IDs and contact details of 15,631 people (employees, former employees, vendor staff) |
| Cause | External attack on the construction management system ECOMS (path undisclosed) |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 8.27: The internal construction management system ECOMS suffered an external attack and personal data leaked. [Reported]
- 8.31: The company posted a notice on its website of the leak of names, login IDs, mobile numbers, emails, employee numbers and job grades, and said it had blocked the system and reported to the relevant authorities. [Official]
- 10.13: Additional notices were sent to former employees who had been misclassified as current staff and notified only via internal email. [Reported]
- 10.21: At the parliamentary audit, the number affected was disclosed as 15,631 (6,066 current, 5,022 former, 4,543 vendor staff). [Reported]

## 2. Attack Techniques

- On August 27, the internal construction management system ECOMS suffered an external attack; the specific intrusion path was not disclosed. [Reported] ([Dailysecu (데일리시큐), Rep. Son Myung-soo points to leak of data on 5,022 Lotte Chemical former employees (2026.10.22)](https://www.dailysecu.com/news/articleView.html?idxno=208983))
- Former employees' data had not been destroyed on time, so about one third of those affected were former employees. [Reported] ([iNews24 (아이뉴스24), [2026 Parliamentary Audit] Lotte Chemical personal data of 15,631 leaked (2026.10.21)](https://m.inews24.com/v/2017557))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Alryujo notice summary; News Journalism; Dailysecu; iNews24; Business Post

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review the remote-access and authentication segments of externally accessible business systems (such as ECOMS) and minimize vendor account access. (based on inferred path)
- **Cause undisclosed:** Destroy data on former employees and on vendor staff whose engagement ended in line with retention periods, to reduce leak scope.

## References

- Alryujo (알류조), [Lotte Chemical] Some employee personal data leaked in hack of internal system (ECOMS) (notice summary, 2026.8): https://www.alryujo.com/375
- News Journalism (뉴스저널리즘), Lotte Chemical internal system breached… some employee personal data leaked (2026.9.1): https://www.ngetnews.com/news/articleView.html?idxno=552927
- iNews24, [2026 Parliamentary Audit] Lotte Chemical personal data of 15,631 leaked… Song Kyung-hee: "We will check compliance with obligations" (2026.10.21): https://m.inews24.com/v/2017557
- Dailysecu, Rep. Son Myung-soo points to leak of data on 5,022 Lotte Chemical former employees… some notifications also missed (2026.10.22): https://www.dailysecu.com/news/articleView.html?idxno=208983

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
