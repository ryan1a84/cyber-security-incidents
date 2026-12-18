# [Incident Record] Shinbo (신보), Nowsnet (나우스넷), Gwangan E&C (광안이앤씨) (3 related companies)

> Summary: Possible leak of names, resident registration numbers, account numbers, etc.; scale undisclosed. External intrusion into the three companies' websites and business systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-SHINBO-AFFILIATES |
| Target | Shinbo, Nowsnet, Gwangan E&C (3 related companies) |
| Category | Domestic |
| Occurred | Around 12.8 |
| Disclosed | 12.14 (Gwangan E&C 12.16) |
| Type | Website and business system intrusion |
| Damage | Possible leak of names, resident registration numbers, account numbers, etc.; scale undisclosed |
| Cause | External intrusion into the three companies' websites and business systems; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-17 |

## 1. Incident Overview

- Around 12.8: Electrical and telecom construction companies Shinbo and Nowsnet confirmed signs of external breaches of their websites and business systems. The two companies share the same office building and their notices have identical text. [Reported]
- 12.14: The two companies' notices were reported as disclosing a possible leak of names, resident registration numbers, account numbers, contact details and emails. The affected groups (employees, vendors/partners, clients) and scale were not stated. [Reported]
- 12.16: Gwangan E&C, a related party of the two companies according to audit reports, also confirmed a breach in the same period and announced a possible leak of the same items. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. Whether the three companies' breaches stemmed from shared infrastructure or a single path has also not been confirmed. [Reported] ([NBN TV (내외경제TV), Simultaneous attack on Shinbo and Nowsnet, possible leak of resident registration and account numbers (2026.12.14)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029000))
- The companies blocked the external intrusion path, applied security measures to related accounts, and advised changing passwords on external services using the same password. [Reported] ([NBN TV, Gwangan E&C business system attacked… possible leak of resident registration numbers and accounts (2026.12.16)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029087))
- Where we looked: 2 NBN TV reports, Dailysecu breaking news list, web search (Shinbo Nowsnet Gwangan E&C personal data leak).

## 3. Prevention Checkpoints

- **Cause undisclosed:** If affiliates share websites and business systems or outsource them to the same company, immediately extend a breach at one to inspections of the others.
- **Personal data retention:** Do not keep vendor/partner and client contacts' resident registration numbers and account numbers in business systems, or encrypt them.

## References

- NBN TV, Simultaneous attack on Shinbo and Nowsnet, possible leak of resident registration and account numbers (2026.12.14): https://www.nbntv.co.kr/news/articleView.html?idxno=4029000
- NBN TV, Gwangan E&C business system attacked… possible leak of resident registration numbers and accounts (2026.12.16): https://www.nbntv.co.kr/news/articleView.html?idxno=4029087

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
