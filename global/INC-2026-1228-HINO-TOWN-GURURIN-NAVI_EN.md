# [Incident Record] Hino Town (Gururin Hino Navi tourism app, run by Egg, Shiga, Japan)

> Summary: Users’ names, addresses, phones, emails and usage records possibly leaked; scale undisclosed. An outsider downloaded a user data file held by the operator.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-HINO-TOWN-GURURIN-NAVI |
| Target | Hino Town (Gururin Hino Navi tourism app, run by Egg, Shiga, Japan) |
| Category | Overseas |
| Occurred | 12.8 |
| Disclosed | 12.28 |
| Type | Supply chain |
| Damage | Users’ names, addresses, phones, emails and usage records possibly leaked; scale undisclosed |
| Cause | An outsider downloaded a user data file held by the operator |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.8: A file with user data was read from outside. [Official]
- The operator’s check revealed it on 12.25 and access was blocked. Passwords and birth dates were not included. [Official]

## 2. Attack Techniques

- The file was downloaded without permission. The method is under investigation. [Official] ([Hino Town, Possible leak from Gururin Hino Navi (2026.12.28)](https://www.town.shiga-hino.lg.jp/0000009138.html))
- Where we looked: Hino Town notice.

## 3. Prevention Checkpoints

- **User files:** Check whether export files on the app server open to anyone with the address.

## References

- Hino Town, Possible leak from Gururin Hino Navi (2026.12.28): https://www.town.shiga-hino.lg.jp/0000009138.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
