# [Incident Record] Saltware (솔트웨어) (FitCloud)

> Summary: Unauthorized access to some customers' AWS accounts, integration keys presumed leaked. After an MSP account was hijacked, admin credentials were used to access customers' AWS.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1203-SALTWARE |
| Target | Saltware (FitCloud) |
| Category | Domestic |
| Occurred | 12.2 |
| Disclosed | 12.3 |
| Type | Supply chain (cloud MSP) |
| Damage | Unauthorized access to some customers' AWS accounts, integration keys presumed leaked |
| Cause | After an MSP account was hijacked, admin credentials were used to access customers' AWS |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-17 |

## 1. Incident Overview

- After an MSP account was hijacked, admin credentials were used to access customers' AWS
- 12.2: FitCloud account hijacked, internal intrusion and admin credentials stolen [Reported]
- Unauthorized access to some customers' AWS accounts with admin privileges [Official]
- Customers asked to revoke integration keys, reissue IAM keys and review CloudTrail [Reported]
- 12.16: A website notice confirmed unauthorized access to customer AWS accounts and a leak of customer contacts' login IDs for the billing portal. From 12.8, access from overseas IPs was blocked and MFA made mandatory; the number of affected customers was not disclosed. [Reported]

## 2. Attack Techniques

- What leaked were AWS integration access keys that customers had entrusted for cost lookups. [Reported] ([TheElec (디일렉), Saltware hacked... even customers' AWS accounts accessed without authorization (2026.12.4)](https://www.thelec.kr/news/articleView.html?idxno=66380))
- Customers were asked to review CloudTrail for the "SaltwareCrossAccount" cross-account role. [Reported] ([Boannews (보안뉴스), Saltware breached through one account… customers' AWS keys may have leaked (2026.12.3)](https://www.boannews.com/news/articleView.html?idxno=147772))
- Customers were told to delete root keys without reissuing them, raising concern that root keys were also exposed. [Reported] ([Boannews, Saltware breached through one account… customers' AWS keys may have leaked (2026.12.3)](https://www.boannews.com/news/articleView.html?idxno=147772))
- Customers were told to review resources created after 18:00 on December 2. [Reported] ([Boannews, Saltware breached through one account… customers' AWS keys may have leaked (2026.12.3)](https://www.boannews.com/news/articleView.html?idxno=147772))
- The credentials used in the attack were blocked that night; how the account was taken over is unconfirmed. [Reported] ([Boannews, Saltware breached through one account… customers' AWS keys may have leaked (2026.12.3)](https://www.boannews.com/news/articleView.html?idxno=147772))

## 3. Prevention Checkpoints

- **MSP admin accounts:** Apply MFA and access IP restrictions to FitCloud admin accounts.
- **Customer integration keys:** Grant only read-only permissions for cost lookup integrations and never use root keys.
- **Cross-account roles:** Customers should monitor resource creation in the CloudTrail records of the MSP role.

## References

- Boannews, Saltware breached through one account… customers' AWS keys may have leaked (2026.12.3): https://www.boannews.com/news/articleView.html?idxno=147772
- TheElec, Saltware hacked... even customers' AWS accounts accessed without authorization (2026.12.4): https://www.thelec.kr/news/articleView.html?idxno=66380
- Dailysecu (데일리시큐), Saltware FitCloud hacked… unauthorized access to customers' AWS accounts and personal data leak confirmed (2026.12.16): https://www.dailysecu.com/news/articleView.html?idxno=210267

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
