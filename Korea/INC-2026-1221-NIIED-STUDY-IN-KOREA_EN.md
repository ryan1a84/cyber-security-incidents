# [Incident Record] National Institute for International Education (국립국제교육원) (Study in Korea)

> Summary: Personal data of some members; items and scale undisclosed. Outside attack on a website flaw; type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-NIIED-STUDY-IN-KOREA |
| Target | National Institute for International Education (국립국제교육원) (Study in Korea) |
| Category | Domestic |
| Occurred | 12.18 (confirmed) |
| Disclosed | 12.21 |
| Type | Attack on website |
| Damage | Personal data of some members; items and scale undisclosed |
| Cause | Outside attack on a website flaw; type undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.18: A member data leak from an outside attack was confirmed. [Reported]
- 12.21: Affected members were emailed. On 12.22 an apology and a lookup service were posted. [Reported]

## 2. Attack Techniques

- The institute said it blocked the route and fixed all flaws of the same type. The type is undisclosed. [Reported] ([Dailysecu, NIIED hacked; Study in Korea member data leaked (2026.12.22)](https://www.dailysecu.com/news/articleView.html?idxno=210440))
- Where we looked: Dailysecu, Vegan News.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking authorization on member lookup functions of the public website. (based on inferred path)
- **International student data:** Separate systems that take passport and academic documents from the member DB.

## References

- Dailysecu, NIIED hacked; Study in Korea member data leaked (2026.12.22): https://www.dailysecu.com/news/articleView.html?idxno=210440
- Vegan News, NIIED leaks data of some Study in Korea members (2026.12.23): https://www.vegannews.co.kr/news/article.html?no=428538

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
