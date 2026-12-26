# [Incident Record] COLOPL (mobile games, Japan)

> Summary: 146 internal file names, some containing employee names. Credentials stolen from IT management SaaS Josys used to run malware on work terminals.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-COLOPL |
| Target | COLOPL (mobile games, Japan) |
| Category | Overseas Game Company |
| Occurred | 12.8 confirmed |
| Disclosed | 12.15 |
| Type | Data leak |
| Damage | 146 internal file names, some containing employee names |
| Cause | Credentials stolen from IT management SaaS Josys used to run malware on work terminals |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Mobile game company COLOPL confirmed unauthorized access to some work terminals on December 8 and announced it on December 15. [Reported]
- Some internal file names, 146 in total and including employee names, leaked. The company said file contents and game user data did not. [Official]

## 2. Attack Techniques

- The attacker used credentials taken in the breach of the IT management SaaS Josys. [Reported] ([ScanNetSecurity, COLOPL work terminals accessed with credentials stolen from Josys (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/25/57167.html))
- With them, the attacker ran a malicious program on some work terminals to collect specific information. [Reported] ([ScanNetSecurity, COLOPL work terminals accessed with credentials stolen from Josys (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/25/57167.html))
- Where we looked: COLOPL notice, ScanNetSecurity.

## 3. Prevention Checkpoints

- **Rotate on SaaS breach:** When a device or account management SaaS is breached, reissue linked keys and tokens at once without waiting for notice.
- **Limit remote execution:** Restrict script execution from device management tools to approved jobs and locations.
- **Detect odd deployments:** Raise priority EDR alerts for programs suddenly pushed through management tools.

## References

- ScanNetSecurity, COLOPL work terminals accessed with credentials stolen from Josys (2026.12.25): https://scan.netsecurity.ne.jp/article/2026/12/25/57167.html
- COLOPL notice (2026.12.15): https://colopl.co.jp/news/other/2026121502.php

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
