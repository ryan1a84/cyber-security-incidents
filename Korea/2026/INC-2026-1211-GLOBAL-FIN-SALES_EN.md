# [Incident Record] Global Financial Sales (글로벌금융판매) (Sales Support System WebGOMS (웹곰스))

> Summary: Customer insurance contract information; insurance agents' resident registration numbers and bank accounts (possible). Unauthorized access to vendor/partner accounts via an API vulnerability in the sales support system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-GLOBAL-FIN-SALES |
| Target | Global Financial Sales (Sales Support System WebGOMS) |
| Category | Domestic |
| Occurred | 12.8 |
| Disclosed | 12.11 |
| Type | API vulnerability |
| Damage | Customer insurance contract information; insurance agents' resident registration numbers and bank accounts (possible) |
| Cause | Unauthorized access to vendor/partner accounts via an API vulnerability in the sales support system |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-17 |

## 1. Incident Overview

- 12.8: For about 4 hours 25 minutes, from around 5:30 p.m. to around 9:55 p.m., an outsider illegally accessed the sales support system 'WebGOMS' and viewed some customer and employee information. [Reported]
- 12.9: At around 5 p.m., about 23 hours 30 minutes after the initial intrusion, the company became aware of the incident. [Reported]
- 12.11: It was reported that the company informed people of the items suspected leaked (customer name, date of birth, contact details, insurance policy number, contract name; employee and agent resident registration numbers, bank account information, etc.) and reported to the PIPC, the FSS, the Financial Security Institute and KISA. The actual leaked items and number of people are not finalized. [Reported]
- 12.14: Partner insurer BNP Paribas Cardif Life (BNP파리바카디프생명) announced on its website that about 80 records of its customer information were leaked in this breach. It said it became aware on 12.11, is checking the detailed items, and has strengthened identity verification procedures. [Reported]

## 2. Attack Techniques

- The attacker exploited an API vulnerability in the sales support system to gain unauthorized access to vendor/partner accounts. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Global Financial Sales hacked… signs of leak of customer insurance contract information, agents' resident registration numbers and account information (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210192))
- The company blocked the accounts and IP ranges used in the attack, completed an API security patch, and asked employees and agents to change their passwords. [Reported] ([Dailysecu, [Exclusive] Global Financial Sales hacked… signs of leak of customer insurance contract information, agents' resident registration numbers and account information (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210192))

## 3. Prevention Checkpoints

- **Sales support system API:** Re-verify on the server, for every request, the session user and their permission over the queried target, and open vendor/partner accounts only to the functions and data scope they need.
- **Security monitoring:** Since it took about 23 hours from intrusion to detection, set real-time alerts on off-hours access and bulk lookups by vendor/partner accounts.
- **Data:** Mask agents' resident registration numbers and bank account information in sales support screens and API responses, and separate the permission to view them.

## References

- Dailysecu, [Exclusive] Global Financial Sales hacked… signs of leak of customer insurance contract information, agents' resident registration numbers and account information (2026.12.11): https://www.dailysecu.com/news/articleView.html?idxno=210192
- SBS Biz, Cardif Life also leaks customer information… "Breach at partner GA" (2026.12.14): https://biz.sbs.co.kr/amp/article/20000352637

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
