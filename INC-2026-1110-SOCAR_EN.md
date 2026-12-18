# [Incident Record] SOCAR (쏘카)

> Summary: Employee and vendor/partner data, including some masked card and account numbers. External attacker accessed internal management system with stolen internal credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1110-SOCAR |
| Target | SOCAR |
| Category | Domestic |
| Occurred | 11.7 |
| Disclosed | 11.10 |
| Type | Account takeover |
| Damage | Employee and vendor/partner data, including some masked card and account numbers |
| Cause | External attacker accessed internal management system with stolen internal credentials |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- External attacker accessed internal management system with stolen internal credentials
- Around 17:00 on 11.7 abnormal access detected; reported to KISA and the PIPC on 11.8 [Reported]
- Vendor/partner account numbers, encrypted card numbers (partly masked), handler phone numbers [Reported]
- Stolen accounts and credentials revoked, IPs blocked, external access controls strengthened [Official]

## 2. Attack Techniques

- What was breached was an internal work management system built by SOCAR itself, not an external collaboration tool. [Official] ([Boannews (보안뉴스), SOCAR internal management system breached (2026.11.13)](https://www.boannews.com/news/articleView.html?idxno=147260))
- Abnormal access was detected around 17:03 on November 7. [Reported] ([Bloter (블로터), SOCAR employee and vendor personal data leaked (2026.11.13)](https://www.bloter.net/news/articleView.html?idxno=678581))
- Even unused internal email addresses of former employees were viewed. [Reported] ([Bloter, SOCAR employee and vendor personal data leaked (2026.11.13)](https://www.bloter.net/news/articleView.html?idxno=678581))
- On October 7, data of 248 people was separately leaked via abnormal access to a member information lookup function. [Reported] ([News Spirit (뉴스피릿), SOCAR has two personal data leaks in one month (2026.11.15)](https://www.newsspirit.kr/news/articleView.html?idxno=33091))

## 3. Prevention Checkpoints

- **Internal management system:** Apply MFA and source IP restrictions to logins to the internal work management system.
- **Management system lookups:** Detect bulk lookups of employee and vendor/partner data by a single account.

## References

- Bloter, SOCAR employee and vendor/partner personal data leaked… card and account numbers included (2026.11.13): https://www.bloter.net/news/articleView.html?idxno=678581
- Boannews, SOCAR internal management system breached, employee and vendor/partner data leaked (2026.11.13): https://www.boannews.com/news/articleView.html?idxno=147260
- News Spirit, SOCAR has two personal data leaks in one month (2026.11.15): https://www.newsspirit.kr/news/articleView.html?idxno=33091

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
