# [Incident Record] Serveone (서브원) (business support system)

> Summary: Data of employees and of client and vendor/partner employees; encrypted SSO account information. Unauthorized access to the business support system by an external attacker (path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1114-SERVEONE |
| Target | Serveone (business support system) |
| Category | Domestic |
| Occurred | 11.10 |
| Disclosed | 11.14 |
| Type | Unauthorized access |
| Damage | Data of employees and of client and vendor/partner employees; encrypted SSO account information |
| Cause | Unauthorized access to the business support system by an external attacker (path undisclosed) |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.10: An external attacker gained unauthorized access to the business support system. [Reported]
- 11.12: The company became aware of the breach. [Reported]
- 11.14: A website notice disclosed the leak of names, user IDs, emails, dates of birth, office addresses and phone numbers, encrypted single sign-on (SSO) account information, employee numbers, departments, job grades and mobile numbers of Serveone staff and employees of some clients and vendors/partners. The company said resident registration numbers, card/payment information and passport numbers were not leaked. [Reported]
- 12.3: It was reported that the company had blocked attack IPs, revoked stolen access permissions, shut down the breached system and reported to the relevant authorities. The number of people affected, the number of clients and vendors/partners, and the intrusion path were not disclosed. [Reported]

## 2. Attack Techniques

- An external attacker gained unauthorized access to the business support system. The specific intrusion path was not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Corporate MRO specialist Serveone hacked… personal data of employees as well as clients and vendors leaked (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209913))
- Since the company listed 'revoking stolen access permissions' as a measure, some access permission appears to have fallen into the attacker's hands. [Inferred] ([Dailysecu, [Exclusive] Corporate MRO specialist Serveone hacked… personal data of employees as well as clients and vendors leaked (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209913))

## 3. Prevention Checkpoints

- **SSO and business support system accounts:** Reset passwords and sessions of all possibly stolen SSO accounts in bulk and apply MFA to management functions. (based on inferred path)
- **Access anomaly detection:** Set real-time alerts on bulk lookups and abnormal-IP logins in the business support system, to shorten the two days it took to notice.
- **Notifying clients and vendors/partners:** Review, together with clients and vendors/partners, the integrated systems where the leaked SSO account information is used.

## References

- Dailysecu, [Exclusive] Corporate MRO specialist Serveone hacked… personal data of employees as well as clients and vendors leaked (2026.12.3): https://www.dailysecu.com/news/articleView.html?idxno=209913

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
