# [Incident Record] Korea Food Industry Association (한국식품산업협회) (Training Site LMS)

> Summary: 8 data items, including IDs and encrypted passwords, of 112,728 training completers. Abnormal access presumed to be an external attack; signs that a file containing personal data was created.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0626-KFIA-LMS |
| Target | Korea Food Industry Association (Training Site LMS) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 6.26 |
| Type | Abnormal external access |
| Damage | 8 data items, including IDs and encrypted passwords, of 112,728 training completers |
| Cause | Abnormal access presumed to be an external attack; signs that a file containing personal data was created |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 6.24: Mediopia Tech (메디오피아테크), the operator of the training site (LMS), found abnormal access presumed to be an external attack and signs that a file containing personal data had been created, during a system inspection. [Reported]
- 6.26: The association notified first-half training completers of the signs of a leak via a website notice and individual text messages. [Official]
- 6.28: The affected population was reported as 112,728 people (about 113,000 in reports), and the items as 8 types: ID, encrypted password, name, gender, job title, company phone number, mobile phone, and email. The association said it isolated the affected server, blocked the attacking IP, strengthened its firewall, and then reported to the relevant authorities. [Reported]
- 6.28: Criticism of poor management also emerged, as the association's privacy policy had not been updated since it was posted in 2012 and still listed a privacy officer who had left the organization. [Reported]

## 2. Attack Techniques

- Traces of abnormal access presumed to be an external attack and of personal-data file creation were found during the outsourced operator's system inspection. [Reported] ([Yonhap News (연합뉴스) (republished by Supple), 113,000 people's data leaked from Food Industry Association… poor personal data management criticized (2026.6.28)](https://supple.kr/news/cmqxqpx7y001jx8t8qpz82a6k))
- The association said it isolated the affected server and blocked the attacking IP but did not disclose the intrusion path or vulnerability. [Reported] ([Herald Economy (헤럴드경제), Signs of data leak of 113,000 people at Food Industry Association… 8 items including passwords (2026.6.28)](https://www.heraldk.com/article/2026062802453981186))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Yonhap News; Herald Economy; reports citing the association's notice

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review access control over the outsourced LMS's admin and file-creation functions and detection of abnormal file creation.
- **Cause undisclosed:** Reduce exposure by deleting member data first where it is past the retention period after training completion (1 year from sign-up).

## References

- Yonhap News (republished by Supple), 113,000 people's data leaked from Food Industry Association… poor personal data management criticized (2026.6.28): https://supple.kr/news/cmqxqpx7y001jx8t8qpz82a6k
- Herald Economy, Signs of data leak of 113,000 people at Food Industry Association… 8 items including passwords (2026.6.28): https://www.heraldk.com/article/2026062802453981186

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
