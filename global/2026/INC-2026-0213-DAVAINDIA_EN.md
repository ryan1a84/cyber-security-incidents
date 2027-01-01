# [Incident Record] DavaIndia Pharmacy (India)

> Summary: About 17,000 orders and management functions of 883 stores exposed. An unauthenticated admin API allowed creation of super-admin accounts.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0213-DAVAINDIA |
| Target | DavaIndia Pharmacy (India) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.13 |
| Type | Data exposure |
| Damage | About 17,000 orders and management functions of 883 stores exposed |
| Cause | An unauthenticated admin API allowed creation of super-admin accounts |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The website of DavaIndia (Zota Healthcare), an Indian pharmacy chain with more than 2,300 stores, had an open admin API that allowed anyone to create a 'super-admin' account without authentication [Reported]. A security researcher found and reported it, and there were no signs of exploitation [Reported].

## 2. Attack Techniques

- Through a poorly secured admin API, an unauthenticated user could create a high-privilege 'super-admin' account. [Reported] ([TechCrunch, India's major pharmacy chain exposed customer data and internal systems (2026.2)](https://techcrunch.com/2026/02/13/indias-major-pharmacy-chain-exposed-customer-data-and-internal-systems/))
- Judging by system timestamps, this interface had been open since late 2024. [Reported] ([TechCrunch, India's major pharmacy chain exposed customer data and internal systems (2026.2)](https://techcrunch.com/2026/02/13/indias-major-pharmacy-chain-exposed-customer-data-and-internal-systems/))
- Names, contact details, addresses, payment amounts and purchased medicines from about 17,000 online orders, and the prices, prescription requirements and discount settings of 883 stores were exposed. [Reported] ([TechCrunch, India's major pharmacy chain exposed customer data and internal systems (2026.2)](https://techcrunch.com/2026/02/13/indias-major-pharmacy-chain-exposed-customer-data-and-internal-systems/))
- The researcher reported it to India's CERT-In in August 2025, it was fixed within a few weeks, and the details were published on February 13. [Reported] ([TechCrunch, India's major pharmacy chain exposed customer data and internal systems (2026.2)](https://techcrunch.com/2026/02/13/indias-major-pharmacy-chain-exposed-customer-data-and-internal-systems/))

## 3. Prevention Checkpoints

- **Admin API:** Always check authentication and authorization on the server for admin function APIs, and block the account creation API from outside.
- **Catch it earlier:** Extract the API list before deployment and automatically check for unauthenticated admin paths.
- **Reduce damage:** Set immediate alerts on admin account creation and privilege change events.

## References

- TechCrunch, India's major pharmacy chain exposed customer data and internal systems (2026.2): https://techcrunch.com/2026/02/13/indias-major-pharmacy-chain-exposed-customer-data-and-internal-systems/
- Privacy Guides, Data Breach Roundup (Feb 13 – Feb 19, 2026) (2026.2): https://www.privacyguides.org/posts/2026/02/20/data-breach-roundup-feb-6-feb-12-2026-2

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
