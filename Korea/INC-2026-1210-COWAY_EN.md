# [Incident Record] Coway (코웨이)

> Summary: About 78,000 people, including card expiry dates for 900. Authentication vulnerability in the sales agent app, disguised as normal lookups.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-COWAY |
| Target | Coway |
| Category | Domestic |
| Occurred | 12.8 |
| Disclosed | 12.10 |
| Type | Authentication vulnerability |
| Damage | About 78,000 people, including card expiry dates for 900 |
| Cause | Authentication vulnerability in the sales agent app, disguised as normal lookups |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Exploitation of an authentication vulnerability in the mobile ordering system for sales agents ("Cody") [Reported]
- Disguised as normal lookups by sales agents, customer lists were collected from 02:13 on December 8 to 00:44 on December 9 [Reported].
- The company replaced credentials and signing keys [Official].
- Employee and vendor apps need the same level of authentication and query rate limits as customer apps [Inferred].

## 2. Attack Techniques

- Around 00:14 on December 9, the company confirmed a leak caused by abnormal external access. [Reported] ([Smart Today (스마트투데이), Personal data of 78,000 Coway customers leaked (2026.12.10)](https://www.smarttoday.co.kr/ko-kr/articles/114508))
- In addition to replacing credentials and signing keys, a new authentication scheme was applied. [Official] ([Yonhap News (연합뉴스) (reprinted by Korean Center), Data of 78,000 Coway customers leaked (2026.12.10)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1452370))
- The company said it would re-review authentication and access control across its customer data systems. [Official] ([Yonhap News (reprinted by Korean Center), Data of 78,000 Coway customers leaked (2026.12.10)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1452370))
- Technical details such as the token/API structure or whether sales agent accounts were taken over were not disclosed. [Reported] ([Smart Today, Personal data of 78,000 Coway customers leaked (2026.12.10)](https://www.smarttoday.co.kr/ko-kr/articles/114508))

## 3. Prevention Checkpoints

- **Sales agent app:** Apply the same level of authentication to the sales agent ordering app as to the customer app.
- **Query volume:** Set a per-agent-account cap on customer lookups and alerts for bulk lookups in the early morning.
- **Card expiry dates:** Remove card expiry dates from sales agent app lookup responses.

## References

- Financial News (파이낸셜뉴스), Coway leak of 78,000 people (2026.12.10): https://www.fnnews.com/news/202612101543020656
- Supple (서플), Coway leak path (2026.12.10): https://supple.kr/news/cmxh6gqk87rz5gl1gp9ccsh79
- Smart Today, Personal data of 78,000 Coway customers leaked (2026.12.10): https://www.smarttoday.co.kr/ko-kr/articles/114508
- Yonhap News (reprinted by Korean Center), Data of 78,000 Coway customers leaked (2026.12.10): https://www.koreancenter.or.kr/news/articleView.html?idxno=1452370

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
