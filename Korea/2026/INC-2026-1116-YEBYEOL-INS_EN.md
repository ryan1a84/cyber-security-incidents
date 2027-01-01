# [Incident Record] Yebyeol Insurance (예별손해보험) (LK Insurance Brokerage group insurance claims system)

> Summary: Names, resident registration numbers, mobile phone numbers, etc. of 66 insured persons. Unauthorized outsider access to the outsourced broker's claims system; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-YEBYEOL-INS |
| Target | Yebyeol Insurance (LK Insurance Brokerage group insurance claims system) |
| Category | Domestic |
| Occurred | 10.25 |
| Disclosed | 11.16 |
| Type | Outsourced processor system hack |
| Damage | Names, resident registration numbers, mobile phone numbers, etc. of 66 insured persons |
| Cause | Unauthorized outsider access to the outsourced broker's claims system; method undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.25: From October 25 to 27, the group insurance claims service system of outsourced processor LK Insurance Brokerage (엘케이보험중개) was hacked. [Reported]
- 11.16: Yebyeol Insurance announced on its website the leak of data of 66 insured persons under one group accident insurance contract from July 2021 to July 2022. [Official]
- 11.23: It was reported that names, resident registration numbers, dates of birth, mobile phone numbers, login IDs and employer names were included, and that it reported to KISA and the PIPC. [Reported]

## 2. Attack Techniques

- An outsider accessed the insurance brokerage processor's group insurance claims system and extracted the stored data. The specific method has not been disclosed. [Reported] ([Saturday Economy (토요경제), Yebyeol Insurance processor hacked… personal data of 66 insured persons leaked (2026.11.23)](https://sateconomy.co.kr/news/view/1065585652326066))
- The processor blocked the access path, remediated the security vulnerability and blocked the attacking IPs and overseas access. [Reported] ([Saturday Economy, Yebyeol Insurance processor hacked… personal data of 66 insured persons leaked (2026.11.23)](https://sateconomy.co.kr/news/view/1065585652326066))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Saturday Economy; web search (Yebyeol Insurance LK Insurance Brokerage leak)

## 3. Prevention Checkpoints

- **Cause undisclosed:** The outsourcing company should directly verify the results of the vulnerability assessment of the brokerage processor's claims system and whether overseas access is blocked.
- **Cause undisclosed:** Have the processor destroy data past its retention period, such as insured-person data of expired group insurance contracts.

## References

- Saturday Economy, Yebyeol Insurance processor hacked… personal data of 66 insured persons leaked (2026.11.23): https://sateconomy.co.kr/news/view/1065585652326066

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
