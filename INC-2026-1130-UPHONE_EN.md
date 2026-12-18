# [Incident Record] Min Byoung-chul Education Group (민병철교육그룹) (phone/video English service Min Byoung-chul Uphone (민병철유폰))

> Summary: Enrolled members' names, IDs, payment history; scale undisclosed. Abnormal external access, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1130-UPHONE |
| Target | Min Byoung-chul Education Group (phone/video English service Min Byoung-chul Uphone) |
| Category | Domestic |
| Occurred | 11.20 |
| Disclosed | 11.30 |
| Type | Abnormal external access |
| Damage | Enrolled members' names, IDs, payment history; scale undisclosed |
| Cause | Abnormal external access, intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.20: There was abnormal external access in the early morning. [Reported]
- 11.27: The company confirmed a leak of free-trial applicants' data, and on 11.28 a leak of enrolled members' data. [Reported]
- 11.30: Via a website notice and individual email/SMS notifications, it announced the leak of enrolled members' names, IDs, member ID numbers, employer company names, enrolled courses, payment and refund amounts, etc., and of levels, scores, instructor comments, etc. of free-lesson applicants from 2020.10 to 2023.1. It did not disclose the number of people and reported to the relevant authorities. [Reported]

## 2. Attack Techniques

- The company only said there had been abnormal external access, and did not disclose the intrusion path, vulnerability or scope of access. [Reported] ([Dailysecu (데일리시큐), Min Byoung-chul Uphone hacked… enrolled members' personal data, payment history and even instructor evaluation data leaked (2026.12.2)](https://www.dailysecu.com/news/articleView.html?idxno=209905))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu original article; no link to a company notice or regulator in the article text

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check whether the course/payment management system and admin pages are externally exposed, and apply two-step authentication and IP restrictions to admin access.
- **Cause undisclosed:** Immediately destroy data that has served its purpose, such as free-trial applicant data from a program that ended in 2023, to reduce the scope of damage.

## References

- Dailysecu, Min Byoung-chul Uphone hacked… enrolled members' personal data, payment history and even instructor evaluation data leaked (2026.12.2): https://www.dailysecu.com/news/articleView.html?idxno=209905

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
