# [Incident Record] HiLokal (하이로컬) (language exchange app)

> Summary: Members' email, phone, IP and some messages, trainer applications, some PayPal accounts; scale undisclosed. Internal backup file downloaded through a flaw; type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-HILOKAL |
| Target | HiLokal (하이로컬) (language exchange app) |
| Category | Domestic |
| Occurred | 12.21 |
| Disclosed | 12.22 |
| Type | System vulnerability exploited |
| Damage | Members' email, phone, IP and some messages, trainer applications, some PayPal accounts; scale undisclosed |
| Cause | Internal backup file downloaded through a flaw; type undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- 12.21 about 20:30 to 12.22 about 01:30: Unauthorized access lasted about five hours. [Reported]
- 12.22: KISA was told. The leak was reported to the PIPC on 12.23. [Reported]
- Some members' encrypted passwords and payout data were included. All members were logged out. [Reported]
- The same intrusion hit HiWorker, its interpretation service for industrial sites, about 30 minutes later (reported 12.27). Client members' names, login IDs, roles, departments, jobs and titles were viewed. [Reported]
- For some HiWorker users, pre-work safety meeting (TBM) chats and hazardous material records were included. Business card data in sales documents was also downloaded. The number of clients and people is undisclosed. [Reported]

## 2. Attack Techniques

- The attacker downloaded an internal backup file and read trainer applications and member data. [Reported] ([NBN TV, HiLokal member and trainer applicant data leaked (2026.12.25)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029729))
- The company fixed the flaw and limited outside access to internal systems. The flaw type is undisclosed. [Reported] ([NBN TV, HiLokal member and trainer applicant data leaked (2026.12.25)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029729))
- Where we looked: two NBN TV reports, HiWorker website (apology not found), one web search.

## 3. Prevention Checkpoints

- **Backups:** Encrypt them and store them where service servers cannot reach.
- **Internal systems:** Block outside access by default. (based on inferred path)

## References

- NBN TV, HiLokal member and trainer applicant data leaked (2026.12.25): https://www.nbntv.co.kr/news/articleView.html?idxno=4029729
- NBN TV, HiWorker also breached; TBM chats and hazardous material records leaked (2026.12.27): https://www.nbntv.co.kr/news/articleView.html?idxno=4029749

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
