# [Incident Record] Apify (web scraping platform, Czech Republic)

> Summary: Some customer payment information, password hashes, 2FA recovery codes and tokens. Accounts accessed after obtaining further credentials with stolen credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1112-APIFY |
| Target | Apify (web scraping platform, Czech Republic) |
| Category | Overseas |
| Occurred | 11.9–11.10 (discovered 11.11) |
| Disclosed | 11.12 |
| Type | Data leak |
| Damage | Some customer payment information, password hashes, 2FA recovery codes and tokens |
| Cause | Accounts accessed after obtaining further credentials with stolen credentials |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Czech web scraping company Apify, with about 91,000 customers, confirmed on November 12 that some customer data had been accessed [Official].
- It did not disclose the number of affected accounts and notified affected customers individually [Official].

## 2. Attack Techniques

- The attacker used one stolen credential to obtain other credentials and accessed related Apify accounts. [Official] ([SecurityWeek, Apify Confirms Customer Data Accessed in Cyberattack (2026.11)](https://www.securityweek.com/apify-confirms-customer-data-accessed-in-cyberattack/))
- According to the breach notice, salted password hashes, 2FA recovery codes, and Google and GitHub login tokens were also included. [Reported] ([SecurityWeek, Apify Confirms Customer Data Accessed in Cyberattack (2026.11)](https://www.securityweek.com/apify-confirms-customer-data-accessed-in-cyberattack/))
- The company rotated internal secrets and cut some OAuth connections such as GitHub, but said there was no evidence OAuth was the intrusion path. [Official] ([SecurityWeek, Apify Confirms Customer Data Accessed in Cyberattack (2026.11)](https://www.securityweek.com/apify-confirms-customer-data-accessed-in-cyberattack/))

## 3. Prevention Checkpoints

- **Chained credentials:** Eliminate storage locations from which other secrets can be pulled out of one account, and consolidate them in a vault.
- **Token storage:** Keep 2FA recovery codes and OAuth tokens under a separate encryption key.
- **Session revocation:** Have a procedure to revoke and reissue all tokens at once when breached.

## References

- SecurityWeek, Apify Confirms Customer Data Accessed in Cyberattack (2026.11.13): https://www.securityweek.com/apify-confirms-customer-data-accessed-in-cyberattack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
