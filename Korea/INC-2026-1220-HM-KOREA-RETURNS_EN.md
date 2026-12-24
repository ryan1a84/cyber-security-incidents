# [Incident Record] H&M Korea (vendor return service)

> Summary: Name, email, phone, address, order and return data of customers; scale undisclosed. Hack of an external provider's return service.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1220-HM-KOREA-RETURNS |
| Target | H&M Korea (vendor return service) |
| Category | Domestic |
| Occurred | 12.07 |
| Disclosed | 12.20 |
| Type | Attack on vendor system |
| Damage | Name, email, phone, address, order and return data of customers; scale undisclosed |
| Cause | Hack of an external provider's return service |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.7: An external provider's return service was attacked and customer data was viewed. [Reported]
- 12.20: The company announced it. Resident numbers, cards and passwords were not included. [Reported]

## 2. Attack Techniques

- The company said exposed credentials were replaced and a flaw was fixed. The provider name and method are undisclosed. [Reported] ([NBNTV (내외경제TV) report (2026.12.21)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029467))
- Where we looked: NBNTV (내외경제TV) report.

## 3. Prevention Checkpoints

- **Vendor:** Have the vendor delete customer data once a return is complete.
- **Integration keys:** Rotate vendor credentials regularly and restrict source IPs.

## References

- NBNTV (내외경제TV) report (2026.12.21): https://www.nbntv.co.kr/news/articleView.html?idxno=4029467

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
