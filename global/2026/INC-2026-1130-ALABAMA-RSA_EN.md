# [Incident Record] Retirement Systems of Alabama RSA (member online services, US)

> Summary: Data of at least 4 members likely viewed, online services down for two days. Credential stuffing with passwords leaked elsewhere.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1130-ALABAMA-RSA |
| Target | Retirement Systems of Alabama RSA (member online services, US) |
| Category | Overseas |
| Occurred | 11.30 |
| Disclosed | 11.30 |
| Type | Account takeover |
| Damage | Data of at least 4 members likely viewed, online services down for two days |
| Cause | Credential stuffing with passwords leaked elsewhere |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The site was attacked on the morning of Monday 11.30, shut down, and reopened on the afternoon of 12.1. [Reported]
- The agency manages pensions for nearly 400,000 residents. It said money cannot be moved through the site. [Reported]

## 2. Attack Techniques

- It was an AI-assisted credential stuffing attack that tried usernames and passwords from other sites. [Reported] ([Alabama Reporter, Alabama retirement board gives website cyberattack update (2026.12.10)](https://www.alreporter.com/2026/12/10/alabama-retirement-board-reviews-pension-gains-gives-website-cyberattack-update))
- Where we looked: Alabama Reporter, The Record.

## 3. Prevention Checkpoints

- **Member login:** Turn on MFA by default and reject passwords known to be leaked.
- **Login anomaly detection:** Add a challenge when failures surge, even across many IPs.

## References

- Alabama Reporter, Alabama retirement board gives website cyberattack update (2026.12.10): https://www.alreporter.com/2026/12/10/alabama-retirement-board-reviews-pension-gains-gives-website-cyberattack-update
- The Record, Government systems in Illinois, Alabama taken down after cybersecurity incidents (2026.12.01): https://therecord.media/cyberattacks-at-cook-county-circuit-court-alabama-pension-site

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
