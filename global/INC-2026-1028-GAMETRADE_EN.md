# [Incident Record] GameTrade (game account and item marketplace, Japan)

> Summary: 3,385,480 emails, about 1.5 million password hashes and 246,931 bank accounts. Web system flaw used to run unauthorized program on servers.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1028-GAMETRADE |
| Target | GameTrade (game account and item marketplace, Japan) |
| Category | Overseas |
| Occurred | 10.27 |
| Disclosed | 10.28 |
| Type | Vulnerability exploitation |
| Damage | 3,385,480 emails, about 1.5 million password hashes and 246,931 bank accounts |
| Cause | Web system flaw used to run unauthorized program on servers |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 10.27 10:14 to 18:59: An unauthorized program ran on the servers. Database data left between 10:42 and 16:52. [Official]
- The first notice came on 10.28 and counts on 10.30. 945,148 phone numbers are also included. [Official]
- Trade messages and digital gift codes were still under review. Card numbers and ID documents are excluded. [Official]

## 2. Attack Techniques

- The attacker entered through a web system flaw, explored inside, then used credentials found to reach the database and file storage. [Official] ([GameTrade, unauthorized access notice no. 2 (2026.10.29)](https://gametrade.jp/official_notifications/285))
- Where we looked: GameTrade notices 2 and 3.

## 3. Prevention Checkpoints

- **Secrets:** Remove database credentials readable from web servers and use short-lived ones.
- **Users:** If the password matches a game account, change that too.

## References

- GameTrade, unauthorized access notice no. 2 (2026.10.29): https://gametrade.jp/official_notifications/285
- GameTrade, unauthorized access notice no. 3 (2026.10.30): https://gametrade.jp/official_notifications/286

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
