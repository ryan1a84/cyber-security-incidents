# [Incident Record] BGF Retail (BGF리테일) (CU School store app, run by Wisop)

> Summary: 48,469 store owners, workers and others; 1,690 unmasked, incl. some salary data. Unauthorized access to the operator’s app server; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-BGF-CU-SCHOOL |
| Target | BGF Retail (BGF리테일) (CU School store app, run by Wisop) |
| Category | Domestic |
| Occurred | 12.21 |
| Disclosed | 12.28 |
| Type | Vendor breach |
| Damage | 48,469 store owners, workers and others; 1,690 unmasked, incl. some salary data |
| Cause | Unauthorized access to the operator’s app server; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.21 22:20 to 12.22 08:41: Access is estimated to have lasted about 10 hours. [Reported]
- It covers 33,122 owners, 15,317 workers and 30 education managers. [Reported]
- For 1,690, mobile numbers, encrypted passwords, salary amounts, social insurance status and more leaked. Masked data of 46,779 was viewed. [Reported]
- This is separate from the early-December CU customer service leak (INC-2026-1211-BGF-CU-CS). [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Naeoe Gyeongje TV, Wisop CU School leak (2026.12.29)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029837))
- Where we looked: Boan News, Naeoe Gyeongje TV (citing the Wisop notice).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check server access logs and admin accounts of outsourced apps first.
- **Training apps:** Do not keep pay or insurance data in a training app.

## References

- Boan News, 48,000 CU owners and workers leaked (2026.12.28): https://www.boannews.com/news/articleView.html?idxno=148285
- Naeoe Gyeongje TV, Wisop CU School leak (2026.12.29): https://www.nbntv.co.kr/news/articleView.html?idxno=4029837

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
