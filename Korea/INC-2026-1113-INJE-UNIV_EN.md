# [Incident Record] Inje University (인제대학교) (course operation site server)

> Summary: 24,011 records of student IDs, staff IDs, names, emails and mobile phones. External attack on the course site server; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1113-INJE-UNIV |
| Target | Inje University (인제대학교) (course operation site server) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.13 |
| Type | External attack (path undisclosed) |
| Damage | 24,011 records of student IDs, staff IDs, names, emails and mobile phones |
| Cause | External attack on the course site server; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.12: The university learned of the external attack on the course operation site server and the personal data leak through a notification from the Ministry of Education (Herald Economy reported the notification as on the 13th). [Reported]
- 11.13: It posted an apology on its website announcing the leak of 24,011 records of student IDs, staff IDs, names, emails and mobile phone numbers, and said passwords, resident registration numbers and alien registration numbers were not included. [Reported]
- 12.2: A report said that in the Ministry of Education's tally, Inje University had the most damage among the 18 affected universities, with 24,011 accounts. [Reported]

## 2. Attack Techniques

- The university said only that it was an external attack and did not disclose the intrusion path or method. [Reported] ([Herald Economy (헤럴드경제), Inje University leaks 24,011 personal data records in server attack (2026.11.14)](https://biz.heraldcorp.com/article/10937172))
- The university learned of the incident not through its own detection but through a Ministry of Education notification. [Reported] ([Kyunghyang Shinmun (경향신문), Student and staff data leaked at Inje University too··· about 24,000 records (2026.11.14)](https://khan.co.kr/article/202611142134001))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Kyunghyang Shinmun; Herald Economy; Maeil Shinmun; web search (Inje University personal data leak)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the external exposure of the course operation site and linked servers, web vulnerabilities, and admin account access logs.
- **Cause undisclosed:** Set up rules to detect bulk queries and exfiltration from academic and course systems so incidents can be caught without outside notification, and warn victims about text messages impersonating the university.

## References

- Kyunghyang Shinmun, Student and staff data leaked at Inje University too··· about 24,000 records (2026.11.14): https://khan.co.kr/article/202611142134001
- Herald Economy, Inje University leaks 24,011 personal data records in server attack (2026.11.14): https://biz.heraldcorp.com/article/10937172
- Maeil Shinmun (매일신문), 18 universities incl. Inje, Pusan National and Chungnam National hit by hacking of about 70,000 accounts…(Roundup) (2026.12.2): https://www.imaeil.com/page/view/2026120214424239566

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
