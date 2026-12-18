# [Incident Record] Black Diamond Korea (outsourced order/shipping ERP)

> Summary: Possible leak of online store order customers' names, contact numbers and addresses. Abnormal third-party access to the servers of an external integrated ERP service provider.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1120-BLACKDIAMOND-KR |
| Target | Black Diamond Korea (블랙다이아몬드 코리아) (outsourced order/shipping ERP) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.20 |
| Type | Outsourced ERP server compromise |
| Damage | Possible leak of online store order customers' names, contact numbers and addresses |
| Cause | Abnormal third-party access to the servers of an external integrated ERP service provider |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.19: The external ERP service provider confirmed signs of a server compromise and notified the company at 7 a.m. [Reported]
- 11.20: The company posted a 'Notice on possible personal data leak due to a breach of the outsourced order system' on its website, disclosing a possible leak of customer names, mobile numbers, delivery addresses and order history. [Official]
- 11.20: The company said, "Based on the investigation so far, no signs have been confirmed that our customers' personal data was actually leaked externally." [Official]
- 11.21: It was reported that the company cut the ERP integration and was moving to a new system, delaying shipments. The ERP provider's name and the number of affected people were not disclosed. [Reported]

## 2. Attack Techniques

- Records of abnormal third-party access were confirmed on the servers of the external integrated ERP service provider used for orders and delivery. The intrusion path into the ERP provider was not disclosed. [Reported] ([Dailysecu (데일리시큐), Black Diamond Korea outsourced ERP server breach… notice of possible customer personal data leak (2026.11.21)](https://www.dailysecu.com/news/articleView.html?idxno=209647))
- The company explained that login passwords, card numbers and bank account information were not stored in or linked to the external ERP and so were excluded. [Reported] ([Dailysecu, Black Diamond Korea outsourced ERP server breach… notice of possible customer personal data leak (2026.11.21)](https://www.dailysecu.com/news/articleView.html?idxno=209647))

## 3. Prevention Checkpoints

- **Outsourced ERP:** Put access controls and log retention for the external ERP provider receiving order data into the contract terms, and set a deadline for notification of breaches.
- **Integration accounts:** Separate ERP integration API keys and accounts per provider and narrow query scope to the items needed for shipping.
- **Retention period:** Have personal data of shipped orders periodically deleted from the ERP.

## References

- Dailysecu, Black Diamond Korea outsourced ERP server breach… notice of possible customer personal data leak (2026.11.21): https://www.dailysecu.com/news/articleView.html?idxno=209647

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
