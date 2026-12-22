# [Incident Record] Thinking Bull (생각하는황소) (test reservation site)

> Summary: Possible leak of students' and parents' names, schools, dates of birth and phone numbers. Intrusion into the test reservation site by an unidentified hacker (path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0918-THINKING-BULL |
| Target | Thinking Bull (test reservation site) |
| Category | Domestic |
| Occurred | 9.17 |
| Disclosed | 9.18 |
| Type | Reservation site intrusion |
| Damage | Possible leak of students' and parents' names, schools, dates of birth and phone numbers |
| Cause | Intrusion into the test reservation site by an unidentified hacker (path undisclosed) |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 9.17: The academy confirmed that an unidentified hacker had broken into the test reservation site. The PIPC received the breach report that night. [Reported]
- 9.18: A website notice said the names, schools, grades and dates of birth of students and parents' phone numbers, for those with test reservation history, had likely leaked. The site was temporarily shut down; the scale was not disclosed. [Official]
- 9.18: Cases of voice phishing and smishing attempts impersonating a child's accident or kidnapping were posted in parent communities. [Reported]

## 2. Attack Techniques

- The academy said only that an "unidentified hacker" broke into the test reservation site; the intrusion path and cause were not disclosed. [Reported] ([Boannews (보안뉴스), Well-known math academy "Thinking Bull" hacked... parents should watch for phishing scams (2026.9.18)](https://www.boannews.com/news/articleView.html?idxno=145947))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: SBS Biz 9.18; Hankyung 9.18; Boannews 9.18, 9.25

## 3. Prevention Checkpoints

- **Cause undisclosed:** Run the same level of vulnerability assessment on auxiliary sites kept outside the main system, such as a level-test reservation site, and require checks on outsourced development before delivery.
- **Cause undisclosed:** Do not collect students' dates of birth or school information not needed for reservations, and destroy past reservation history after the test.

## References

- SBS Biz, "Thinking Bull" academy hacked… possible leak of parent and student data (2026.9.18): https://biz.sbs.co.kr/amp/article/20000335640
- Hankyung (한국경제), Child's school and parents' phone numbers too… personal details at risk from a "level test" (2026.9.18): https://www.hankyung.com/article/2026091845181
- Boannews, Well-known math academy "Thinking Bull" hacked... parents should watch for phishing scams (2026.9.18): https://www.boannews.com/news/articleView.html?idxno=145947

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
