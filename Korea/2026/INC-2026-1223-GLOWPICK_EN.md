# [Incident Record] Glowdayz (글로우데이즈) (cosmetics review app GLOWPICK)

> Summary: 1,176,994 members: names, contacts, addresses, beauty profiles, encrypted passwords. Illegal access to the admin system; path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-GLOWPICK |
| Target | Glowdayz (글로우데이즈) (cosmetics review app GLOWPICK) |
| Category | Domestic |
| Occurred | 11.9 |
| Disclosed | 12.23 |
| Type | Admin system intrusion |
| Damage | 1,176,994 members: names, contacts, addresses, beauty profiles, encrypted passwords |
| Cause | Illegal access to the admin system; path under investigation |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 11.9 about 00:56: Outsiders entered the admin system and viewed member data. [Official]
- 12.23 about 11:11: It was found 44 days later and announced that day. A 12.24 notice added encrypted passwords. [Official]
- Items differ by member. Members who only use social login have no password exposed. [Official]
- All passwords were invalidated, and it was reported to the PIPC and KISA. [Official]

## 2. Attack Techniques

- The admin system was breached. The path and method are under investigation. [Official] ([GLOWPICK, supplementary leak notice (2026.12.24)](https://www.glowpick.com/notices/1391))
- Where we looked: GLOWPICK notice, eToday.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Open the admin system only to the office network or VPN, with MFA.
- **Bulk lookups:** Block and alert when one admin account views tens of thousands of members.

## References

- GLOWPICK, supplementary leak notice (2026.12.24): https://www.glowpick.com/notices/1391
- eToday, 1.17 million GLOWPICK members leaked (2026.12.24): https://www.etoday.co.kr/news/view/2665315

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
