# [Incident Record] Mirae Asset Securities (미래에셋증권)

> Summary: Account numbers of about 3,800 customers, about 35,000 employee records. External IPs made unauthorized queries via vulnerabilities in the mobile web and groupware.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1107-MIRAE-SECURITIES |
| Target | Mirae Asset Securities |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.7 |
| Type | Web service intrusion |
| Damage | Account numbers of about 3,800 customers, about 35,000 employee records |
| Cause | External IPs made unauthorized queries via vulnerabilities in the mobile web and groupware |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- External IPs made unauthorized queries via vulnerabilities in the mobile web and groupware
- 11.4 abnormal access to the mobile web and groupware detected [Official]
- Included employee names and employee numbers, and some emails, phone numbers and encrypted passwords [Reported]
- Server connections cut off and vulnerabilities fixed; reported to the Financial Services Commission, FSS and PIPC [Official]

## 2. Attack Techniques

- On November 4, abnormal access was found in the mobile web phone-verification login service. [Reported] ([Etoday (이투데이), Mirae Asset Securities also hacked… data of about 39,000 customers and employees leaked (2026.11.7)](https://etoday.co.kr/news/view/2645285))
- On November 5, abnormal external access was also found in the internal groupware. [Reported] ([Etoday, Mirae Asset Securities also hacked… data of about 39,000 customers and employees leaked (2026.11.7)](https://etoday.co.kr/news/view/2645285))
- An outsider viewed some data without legitimate access rights. [Reported] ([Etoday, Mirae Asset Securities also hacked… data of about 39,000 customers and employees leaked (2026.11.7)](https://etoday.co.kr/news/view/2645285))
- The groupware is an in-house developed product (mi global), not an external solution. [Reported] ([Business Watch (비즈니스워치), 'Security measures are also confidential'… securities industry on edge after string of hacks (2026.11.10)](https://news.bizwatch.co.kr/article/market/2026/11/10/0029))
- Experts said the problem is more likely with operating staff and policies than with the groupware itself. [Inferred] ([Business Watch, 'Security measures are also confidential'… securities industry on edge after string of hacks (2026.11.10)](https://news.bizwatch.co.kr/article/market/2026/11/10/0029))
- On November 9, the FSS sent on-site inspection staff to the headquarters. [Reported] ([Business Watch, 'Security measures are also confidential'… securities industry on edge after string of hacks (2026.11.10)](https://news.bizwatch.co.kr/article/market/2026/11/10/0029))

## 3. Prevention Checkpoints

- **Phone-verification login:** Check whether the mobile web phone-verification login can be bypassed. (based on inferred path)
- **Internal groupware:** Block direct external access to the in-house groupware and expose it only on the internal network. (based on inferred path)

## References

- Business Watch, Analysis of the Mirae Asset Securities hacking path (groupware) (2026.11.10): https://news.bizwatch.co.kr/article/market/2026/11/10/0029
- Newsis (뉴시스), Mirae Asset Securities hacked, customer and employee data leaked (2026.11.7): https://newsis.com/view/NISX20261107_0003858758
- Money Today Broadcasting (머니투데이방송), Mirae Asset Securities also hacked… some customer and employee data leaked (2026.11.7): https://news.mtn.co.kr/article/2026110709535485346
- Etoday, Mirae Asset Securities also hacked… data of about 39,000 customers and employees leaked (2026.11.7): https://etoday.co.kr/news/view/2645285

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 · 3.8 · 4.5
