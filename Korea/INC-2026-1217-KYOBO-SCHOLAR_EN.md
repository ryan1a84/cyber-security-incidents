# [Incident Record] Kyobo Book Centre (교보문고) (outsourced society website service for its academic paper service; Korean Archaeological Society and others)

> Summary: 11 items of society members, some passwords in plaintext; scale undisclosed. Unauthorized external access to the society website service run by Kyobo Book Centre.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-KYOBO-SCHOLAR |
| Target | Kyobo Book Centre (교보문고) (outsourced society website service for its academic paper service; Korean Archaeological Society and others) |
| Category | Domestic |
| Occurred | 12.9 (signs found) |
| Disclosed | 12.17 (KISA report); society notices 12.19 |
| Type | Breach of outsourced service (society websites) |
| Damage | 11 items of society members, some passwords in plaintext; scale undisclosed |
| Cause | Unauthorized external access to outsourced society website service; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-20 |

## 1. Incident Overview

- 12.9: The company found signs such as unauthorized external access, responded, and asked a specialist security firm to analyze it. [Reported]
- 12.16: The analysis confirmed a personal data leak. It reported the breach to KISA on 12.17 and the leak to the PIPC on 12.18. [Reported]
- 12.19: Leak notices appeared on the websites of societies using the service, including the Korean Archaeological Society (한국고고학회). The number of affected societies and members was not disclosed. [Reported]
- The 11 items are member number, society website ID, encrypted password (some in plaintext), name, English name, email, date of birth, phone number, online paper submission ID, position and department. Resident registration numbers and identity verification data were not collected, the company said. [Reported]

## 2. Attack Techniques

- The attack time, intrusion path and exploited vulnerability were not disclosed. Kyobo said it blocked the attack IPs and bypass IPs and checked and fixed website weaknesses. [Reported] ([Dailysecu, Kyobo Book Centre academic paper service hacked… personal data of members of the Korean Archaeological Society and other societies leaked (2026.12.19)](https://www.dailysecu.com/news/articleView.html?idxno=210366))
- Why some passwords were stored in plaintext, and how many, was not explained. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210366))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
- Where we looked: Dailysecu report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** For a hosting service shared by many societies, check data separation per society and restriction of admin access.
- **Password storage:** Find passwords left in plaintext, convert them to one-way hashes, and have those members set new passwords.
- **Societies (data controllers):** Put security checks and leak notification deadlines into outsourcing contracts, and warn members about targeted phishing impersonating societies or universities.

## References

- Dailysecu, Kyobo Book Centre academic paper service hacked… personal data of members of the Korean Archaeological Society and other societies leaked (2026.12.19): https://www.dailysecu.com/news/articleView.html?idxno=210366

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
