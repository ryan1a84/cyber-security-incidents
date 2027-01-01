# [Incident Record] Unicomz (유니컴즈) (Mobing budget mobile, website and app)

> Summary: 319 SIM orders (291 people): names, phones, addresses; member passwords changed in bulk. Password reset and order lookup functions apparently abused; details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-UNICOMZ-MOBING |
| Target | Unicomz (유니컴즈) (Mobing budget mobile, website and app) |
| Category | Domestic |
| Occurred | 12.29 |
| Disclosed | 12.31 |
| Type | Unauthorized access |
| Damage | 319 SIM orders (291 people): names, phones, addresses; member passwords changed in bulk |
| Cause | Password reset and order lookup functions apparently abused; details undisclosed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.29 02:15–12:10: 319 SIM orders leaked, from customers who got LG U+ network SIMs by same-day delivery. [Reported]
- 12.29 from 18:30, 18 minutes: Website and app member passwords were changed in bulk. The company found no record of a leak during this. [Reported]
- Two customers also lost encrypted order passwords and sign-up data; one of them billing records too. [Reported]

## 2. Attack Techniques

- The company blocked the password reset and order lookup functions. [Reported] ([Naeoe Economic TV, Unicomz Mobing passwords changed and 319 SIM orders leaked (2026.12.31)](https://www.nbntv.co.kr/news/articleView.html?idxno=4030048))
- The blocked functions suggest that features with weak authorization were called directly. [Inferred] ([Naeoe Economic TV, Unicomz Mobing passwords changed and 319 SIM orders leaked (2026.12.31)](https://www.nbntv.co.kr/news/articleView.html?idxno=4030048))
- Where we looked: Naeoe Economic TV, a tracking site. The Mobing notice did not open.

## 3. Prevention Checkpoints

- **Password reset:** Run resets only in a verified session and automatically stop bulk changes in a short time. (based on inferred path)
- **Order lookup:** Check ownership so that an order number alone is not enough. (based on inferred path)

## References

- Naeoe Economic TV, Unicomz Mobing passwords changed and 319 SIM orders leaked (2026.12.31): https://www.nbntv.co.kr/news/articleView.html?idxno=4030048

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
