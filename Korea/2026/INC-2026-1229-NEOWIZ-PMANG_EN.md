# [Incident Record] Neowiz (네오위즈) (Pmang game portal)

> Summary: Member numbers, CI and DI of 56,926 people; closed accounts may be included. Cloud access key abused to copy some storage files out.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-NEOWIZ-PMANG |
| Target | Neowiz (네오위즈) (Pmang game portal) |
| Category | Domestic Game |
| Occurred | 12.10 |
| Disclosed | 12.29 |
| Type | Access key abuse |
| Damage | Member numbers, CI and DI of 56,926 people; closed accounts may be included |
| Cause | Cloud access key abused to copy some storage files out |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- Around 12.10: An outsider sent some cloud storage files out. [Reported]
- 12.11: All access keys were blocked and key credentials replaced. The company reported to the PIPC and KISA. [Reported]
- 12.29: The notice came 18 days after the block. A lookup page was opened for closed accounts. [Reported]
- Names, birth dates, phone numbers, emails, passwords and payment data did not leak. [Reported]
- 12.30: The number reported to authorities was given as 56,926. [Reported]

## 2. Attack Techniques

- The attacker used a cloud service access key. How the key leaked is undisclosed. [Reported] ([Boannews, Neowiz Pmang leak via abused access key (2026.12.29)](https://www.boannews.com/news/articleView.html?idxno=148333))
- Where we looked: Boannews, Naeoe Economic TV. The original Pmang notice could not be read.

## 3. Prevention Checkpoints

- **Access keys:** Replace long-lived keys with temporary credentials. Restrict the rest by IP and bucket.
- **CI/DI:** These values cannot be changed. Encrypt them apart from account data and delete those of closed accounts.

## References

- Boannews, Neowiz Pmang leak via abused access key (2026.12.29): https://www.boannews.com/news/articleView.html?idxno=148333
- Naeoe Economic TV, Neowiz Pmang data leak (2026.12.29): https://www.nbntv.co.kr/news/articleView.html?idxno=4029905
- Metro Seoul, Year-end hacks at Neowiz, Webzen and Smilegate (2026.12.30): https://www.metroseoul.co.kr/article/20261230500727

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
