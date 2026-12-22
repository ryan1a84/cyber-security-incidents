# [Incident Record] KIS Information & Communication (KIS정보통신)

> Summary: 862 records (208 customers, 654 employees), contact numbers and dates of birth. Unauthorized access to the VAN business support web service (UBMS) server.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1121-KIS-INFO |
| Target | KIS Information & Communication |
| Category | Domestic |
| Occurred | 11.18 |
| Disclosed | 11.21 |
| Type | Web service intrusion |
| Damage | 862 records (208 customers, 654 employees), contact numbers and dates of birth |
| Cause | Unauthorized access to the VAN business support web service (UBMS) server |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Unauthorized access to the VAN business support web service (UBMS) server
- 11.18: Unauthorized access to the UBMS server at around 13:10; confirmed at around 06:50 on 11.19 [Reported]
- Contact numbers of customers who inquired about CMS and Semplus, employee numbers of employees with UBMS privileges, etc. [Official]
- Attacking IP blocked, emergency response system activated, reported to the Personal Information Protection Commission (PIPC) and others [Official]
- Not confirmed: whether it is among the 40 electronic financial businesses and P2P lenders announced by the Financial Services Commission (금융위) is unknown because company names were not disclosed.

## 2. Attack Techniques

- The intrusion target was the agency sales management service (UBMS) server. [Reported] ([Newsway (뉴스웨이), Payment infrastructure companies breached too (2026.11.24)](https://newsway.co.kr/news/view?ud=2026112414133784575))
- After the incident, the company stated it blocked the attacking IP and took 'vulnerability removal' measures. [Reported] ([Newsway, Payment infrastructure companies breached too (2026.11.24)](https://newsway.co.kr/news/view?ud=2026112414133784575))
- Because it was technically difficult to determine which information was viewed, all affected people were notified. [Reported] ([Newsway, Payment infrastructure companies breached too (2026.11.24)](https://newsway.co.kr/news/view?ud=2026112414133784575))
- It brought in an external security firm and strengthened monitoring to a 24-hour system. [Reported] ([Newsway, Payment infrastructure companies breached too (2026.11.24)](https://newsway.co.kr/news/view?ud=2026112414133784575))
- In the same period, Welcome Payments (웰컴페이먼츠) had its merchant admin page breached and NHN KCP its customer lookup page. [Reported] ([Electronic Times (전자신문), [Exclusive] NHN KCP, KIS Information & Communication and Welcome Payments breached too (2026.11.24)](https://www.etnews.com/20261124000100))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the externally exposed pages of agency web services such as UBMS.
- **Access records:** Record who viewed what information in UBMS.

## References

- Boannews (보안뉴스), Personal data leaked at Welcome Payments and KIS Information & Communication too (2026.11.24): https://www.boannews.com/news/articleView.html?idxno=147490
- Newsway, Payment infrastructure companies breached too… Welcome Payments, NHN KCP, KIS Information & Communication (2026.11.24): https://newsway.co.kr/news/view?ud=2026112414133784575
- Electronic Times, [Exclusive] NHN KCP, KIS Information & Communication and Welcome Payments breached too (2026.11.24): https://www.etnews.com/20261124000100

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
