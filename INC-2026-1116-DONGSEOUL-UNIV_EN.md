# [Incident Record] Dong Seoul University (동서울대학교) (university portal service)

> Summary: 5,885 faculty and staff records, including encrypted resident registration numbers. An outsider broke into the portal and queried DB tables (method undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-DONGSEOUL-UNIV |
| Target | Dong Seoul University (university portal service) |
| Category | Domestic |
| Occurred | 11.14 |
| Disclosed | 11.16 |
| Type | Portal intrusion and DB theft |
| Damage | 5,885 faculty and staff records, including encrypted resident registration numbers |
| Cause | An outsider broke into the portal and queried DB tables (method undisclosed) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.14: Around 9 a.m., an unauthorized outsider broke into the university portal service and stole faculty and staff personal data. [Reported]
- 11.16: The university posted an apology and leak notice, announcing the leak of 5,885 records of employee number, name, date of birth, gender code and encrypted resident registration number. Whether the record count equals the actual number of people has not been confirmed. [Official/Reported]
- 11.16: It said it had revoked access rights to the leaked DB tables, changed the portal DB account password and suspended some related portal functions. [Reported]
- 11.16: The same day, Dong Seoul University was on the list in a KimJEN post claiming to have obtained data from 31 universities, but a link has not been confirmed. [Reported]

## 2. Attack Techniques

- The university said only that the attacker accessed the portal 'by abnormal means' and did not disclose whether a DB account was stolen or a specific vulnerability exploited. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Dong Seoul University hack leaks 5,885 faculty and staff personal data records… attention on possible link to hacker KimJEN, who claimed attacks on 28 universities (2026.11.16)](https://www.dailysecu.com/news/articleView.html?idxno=209544))
- On the day of the incident, Dong Seoul University was included in the list in a KimJEN dark web forum post claiming to have obtained data from 31 Korean universities, but there is no evidence it is the same attacker. [Claimed] ([Dailysecu, [Exclusive] Dong Seoul University hack leaks 5,885 faculty and staff personal data records… attention on possible link to hacker KimJEN, who claimed attacks on 28 universities (2026.11.16)](https://www.dailysecu.com/news/articleView.html?idxno=209544))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; web search (Dong Seoul University faculty leak); Byline Network (바이라인네트워크) (S2W analysis, no mention of Dong Seoul University)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Reduce the portal web application's DB account privileges to the table level, and store the resident registration number encryption key separately from the DB.
- **DB access auditing:** Detect bulk queries on the faculty and staff table in real time and block them before data leaks.

## References

- Dailysecu, [Exclusive] Dong Seoul University hack leaks 5,885 faculty and staff personal data records… attention on possible link to hacker KimJEN, who claimed attacks on 28 universities (2026.11.16): https://www.dailysecu.com/news/articleView.html?idxno=209544

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
