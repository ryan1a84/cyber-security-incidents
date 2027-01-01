# [Incident Record] IKEA Korea (이케아코리아) (review vendor Yotpo)

> Summary: Review writers' name, nickname, email and order ID leaked. Review vendor Yotpo's system was breached for about two months.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-IKEA-KOREA-YOTPO |
| Target | IKEA Korea (이케아코리아) (review vendor Yotpo) |
| Category | Domestic |
| Occurred | 10.09–12.07 |
| Disclosed | 12.22 |
| Type | Unauthorized access to vendor system |
| Damage | Review writers' first name, nickname, email, order ID; scale undisclosed |
| Cause | Unauthorized outside access to review vendor (Yotpo) system |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-23 |

## 1. Incident Overview

- 10.9–12.7: There was unauthorized outside access to the review vendor's system. [Reported]
- The parent Ingka Group reportedly received Yotpo's breach notice on 12.10 and announced it on 12.17. [Reported]
- 12.22: IKEA Korea emailed membership members. Korean customers who wrote reviews from 2020.4 to 2023.12 had first name, nickname, email and order ID affected; passwords and cards were not. The count was not disclosed. [Reported]

## 2. Attack Techniques

- An outside attacker accessed the review vendor (Yotpo) system without authorization. The method at the vendor is undisclosed. [Reported] ([Consumerwide, 이케아코리아, 개인정보 유출 확인… 위탁사 욧포 두 달 뚫려 주문·이메일 노출 (2026.12.22)](https://www.consumerwide.com/news/articleView.html?idxno=67677))
- The customer notice did not name the vendor and only said 'external service provider'. [Reported]
- Where we looked: Consumerwide report, Dailysecu and Boannews lists.

## 3. Prevention Checkpoints

- **Vendor:** Send review and marketing SaaS only the fields they need, such as order ID and email, and delete old review originals.
- **Contract:** Put a breach notice deadline for vendors in the contract. Access went on for nearly two months.

## References

- Consumerwide, 이케아코리아, 개인정보 유출 확인… 위탁사 욧포 두 달 뚫려 주문·이메일 노출 (2026.12.22): https://www.consumerwide.com/news/articleView.html?idxno=67677

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
