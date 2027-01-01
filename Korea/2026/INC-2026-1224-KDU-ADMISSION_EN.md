# [Incident Record] Far East University (극동대학교) (admissions system and dormitory website)

> Summary: Signs of leak: 91,529 admission rows (incl. resident registration numbers) and 25,603 dormitory records. Signs of breach of admissions and dormitory systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-KDU-ADMISSION |
| Target | Far East University (극동대학교) (admissions system and dormitory website) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.24 |
| Type | External breach (found later) |
| Damage | Signs of leak: 91,529 admission rows (incl. resident registration numbers) and 25,603 dormitory records |
| Cause | Signs of breach of admissions and dormitory systems; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- It was found in a full check after the 12.9 breach of another system (INC-2026-1209-KDU-UNIV). [Reported]
- 12.24 19:07: A notice was posted. Actual exfiltration and the number of people are not settled. [Reported]
- Admission data covers 2015–2027 applicants, with resident registration numbers, addresses and guardians. [Reported]

## 2. Attack Techniques

- The timing and route of the further breach are undisclosed. [Reported] ([Dailysecu, Far East University finds signs of a further leak (2026.12.25)](https://www.dailysecu.com/news/articleView.html?idxno=210491))
- The university blocked access between the systems and linked databases. [Reported] ([Dailysecu, Far East University finds signs of a further leak (2026.12.25)](https://www.dailysecu.com/news/articleView.html?idxno=210491))
- Where we looked: Dailysecu report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check campus web systems that share a database with the one breached earlier.
- **Admission data:** Delete resident registration numbers past retention. Over a decade of data remained.

## References

- Dailysecu, Far East University finds signs of a further leak (2026.12.25): https://www.dailysecu.com/news/articleView.html?idxno=210491

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
