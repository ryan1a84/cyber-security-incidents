# [Incident Record] Kanoya City (disaster map and shelter check-in, via Neogenia, Kagoshima, Japan)

> Summary: 378 disaster map and 95 shelter check-in records: names, addresses, phones and more. Unauthorized access at the development contractor; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-KANOYA-SAIKYU-MAP |
| Target | Kanoya City (disaster map and shelter check-in, via Neogenia, Kagoshima, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.28 |
| Type | Supply chain |
| Damage | 378 disaster map and 95 shelter check-in records: names, addresses, phones and more |
| Cause | Unauthorized access at the development contractor; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- The access took place at Neogenia, the operator’s development contractor. No date is given. [Official]
- The data came from 2024 trials in Takasu and Kawahigashi. Some hashed passwords and birth dates are included. [Official]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([Kanoya City, Leak from disaster map and shelter system (2026.12.28)](https://www.city.kanoya.lg.jp/anzen/bosai/bosai/map/saikyuu.html))
- Where we looked: Kanoya City notice.

## 3. Prevention Checkpoints

- **Trial data:** When a trial ends, have the developer delete user data and confirm it in writing.

## References

- Kanoya City, Leak from disaster map and shelter system (2026.12.28): https://www.city.kanoya.lg.jp/anzen/bosai/bosai/map/saikyuu.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
