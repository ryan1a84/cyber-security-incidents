# [Incident Record] TmaxTibero (티맥스티베로) (internal system GTIMS)

> Summary: Name, employee number, email, mobile and encrypted password of staff and partners; scale undisclosed. Unauthorized database query through a web search function.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-TMAXTIBERO-GTIMS |
| Target | TmaxTibero (티맥스티베로) (internal system GTIMS) |
| Category | Domestic |
| Occurred | 12.21 |
| Disclosed | 12.23 |
| Type | Unauthorized DB query via web search |
| Damage | Name, employee number, email, mobile and encrypted password of staff and partners; scale undisclosed |
| Cause | Unauthorized database query through a web search function |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.21 about 23:03: Unauthorized queries began. They were found in an internal check on 12.22. [Reported]
- 12.23: People were notified. KISA and the PIPC were told. [Reported]
- The company said its products and customer systems are not involved. [Reported]
- Knock-on damage: Affiliate TmaxSoft said on 12.24 that names, staff numbers, company emails, mobile numbers and hashed passwords may have leaked in the same breach. The scale is undisclosed. [Reported]

## 2. Attack Techniques

- The database was read through GTIMS's web search function. The flaw type is undisclosed. [Reported] ([NBN TV, TmaxTibero suspends internal business system (2026.12.24)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029720))
- It looks like SQL injection through the search input. [Inferred] ([NBN TV, TmaxTibero suspends internal business system (2026.12.24)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029720))
- The company stopped the system, revoked database rights and changed passwords. [Reported] ([NBN TV, TmaxTibero suspends internal business system (2026.12.24)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029720))
- Where we looked: NBN TV. The company notice board did not open.

## 3. Prevention Checkpoints

- **Search functions:** Pass input only as bind variables. (based on inferred path)
- **Database accounts:** Let the web search account read only the tables it needs.

## References

- NBN TV, TmaxTibero suspends internal business system (2026.12.24): https://www.nbntv.co.kr/news/articleView.html?idxno=4029720
- Daily Secu, possible leak at TmaxSoft (2026.12.27): https://www.dailysecu.com/news/articleView.html?idxno=210530

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
