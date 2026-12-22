# [Incident Record] Bank of Korea (한국은행) (external online training outsourced provider)

> Summary: 186 employees' names, contact details, job grades and encrypted passwords. Intrusion into the GitHub system used by the training outsourced provider.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0928-BOK-EDU-VENDOR |
| Target | Bank of Korea (external online training outsourced provider) |
| Category | Domestic |
| Occurred | 5.9 |
| Disclosed | 9.28 |
| Type | Outsourced provider breach |
| Damage | 186 employees' names, contact details, job grades and encrypted passwords |
| Cause | Intrusion into the GitHub system used by the training outsourced provider |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 5.9–6.8: An external intruder accessed the system of the personal data outsourced processor handling the BOK's outsourced online training. [Reported]
- 6.11: The outsourced processor notified the BOK of the breach; the BOK notified the affected employees the next day and reported to the PIPC. [Reported]
- 9.28: BOK materials obtained by lawmaker Lee Jong-wook (이종욱, People Power Party) revealed the leak of 186 employees' names, company names, emails, phone numbers, job grades, duties and departments, and encrypted passwords for the provider's site. It was stated that no financial information was leaked. [Reported]

## 2. Attack Techniques

- The breach point was the GitHub system used by the outsourced processor, and information on employees of other member organizations was also leaked. [Reported] ([Money Today Broadcasting (머니투데이방송), Bank of Korea employees' names, phone numbers and passwords leaked… 186 affected (2026.9.28)](https://news.mtn.co.kr/news-detail/2026092810483660387))
- The provider's name and how the GitHub system was entered (e.g., whether an account was hijacked) were not disclosed. [Reported] ([Korea JoongAng Daily, Vendor hack exposes Bank of Korea staff data (2026.9.28)](https://www.koreajoongangdaily.com/korea/vendor-hack-exposes-bank-of-korea-staff-data/12894364))

## 3. Prevention Checkpoints

- **Managing outsourced training providers:** Include, as contractual check items, multi-factor authentication on code repositories and cloud accounts of training providers that receive employee data, and a ban on storing secrets (keys, DB connection details). (based on inferred path)
- **Catch it earlier:** The intrusion lasted a month, so require outsourced processors to detect abnormal access and notify immediately, and audit them regularly.
- **Reduce damage:** Limit employee data passed to external training sites to names and departments, and advise employees not to reuse passwords from work email or internal accounts.

## References

- Money Today Broadcasting, Bank of Korea employees' names, phone numbers and passwords leaked… 186 affected (2026.9.28): https://news.mtn.co.kr/news-detail/2026092810483660387
- iNews24 (아이뉴스24), Hacking attempts on BOK up 4.5-fold in 8 months… data of 186 employees leaked (2026.9.28): https://inews24.com/view/2009524
- Korea JoongAng Daily, Vendor hack exposes Bank of Korea staff data (2026.9.28): https://www.koreajoongangdaily.com/korea/vendor-hack-exposes-bank-of-korea-staff-data/12894364

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
