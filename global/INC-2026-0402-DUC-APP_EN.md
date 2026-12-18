# [Incident Record] Duales (Money Transfer App Duc, Canada)

> Summary: More than 360,000 files including ID cards and passports exposed. Cloud storage without authentication.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0402-DUC-APP |
| Target | Duales (Money Transfer App Duc, Canada) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.2 |
| Type | Data exposure |
| Damage | More than 360,000 files including ID cards, passports and selfies exposed |
| Cause | Password-less cloud storage (staging) left public |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Amazon storage of money transfer app Duc was open without a password, exposing identity verification material accumulated since September 2020 [Reported]. A security researcher found it and informed TechCrunch; whether data actually leaked was not confirmed.

## 2. Attack Techniques

- The storage (bucket) hosted on Amazon opened in a web browser without a password, and its address was also easy to guess. [Reported] ([TechCrunch, Money transfer app Duc exposed thousands of driver's licenses and passports to the open web (2026.4.2)](https://techcrunch.com/2026/04/02/canadian-money-transfer-app-duc-expose-drivers-licenses-passports-amazon-server/))
- More than 360,000 files accumulated daily since September 2020 (ID cards, passports, identity verification selfies, spreadsheets of customer names, addresses and transaction history) were exposed without encryption. [Reported] ([TechCrunch, Money transfer app Duc exposed thousands of driver's licenses and passports to the open web (2026.4.2)](https://techcrunch.com/2026/04/02/canadian-money-transfer-app-duc-expose-drivers-licenses-passports-amazon-server/))
- The CEO called it a 'staging site' but did not explain why real data was there, nor answer whether access logs were kept. [Reported] ([TechCrunch, Money transfer app Duc exposed thousands of driver's licenses and passports to the open web (2026.4.2)](https://techcrunch.com/2026/04/02/canadian-money-transfer-app-duc-expose-drivers-licenses-passports-amazon-server/))
- After TechCrunch made contact, access to the files was blocked, and Canada's Privacy Commissioner began looking into what happened. [Reported] ([TechCrunch, Money transfer app Duc exposed thousands of driver's licenses and passports to the open web (2026.4.2)](https://techcrunch.com/2026/04/02/canadian-money-transfer-app-duc-expose-drivers-licenses-passports-amazon-server/))

## 3. Prevention Checkpoints

- **Cloud storage:** Enforce Block Public Access at the account level and regularly review public buckets.
- **Test environments:** Do not keep real ID or customer data in staging; replace it with pseudonymized data.
- **Access logs:** Storage access logs must be turned on to determine whether data actually leaked during the exposure period.

## References

- TechCrunch, Money transfer app Duc exposed thousands of driver's licenses and passports to the open web (2026.4.2): https://techcrunch.com/2026/04/02/canadian-money-transfer-app-duc-expose-drivers-licenses-passports-amazon-server/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
