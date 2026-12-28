# [Incident Record] Shiga Prefecture (water leak risk project, via Tenchijin, Japan)

> Summary: Addresses and names for leak repairs in Hikone possibly leaked; scale undisclosed. Unauthorized access to the contractor's server; needless personal data was handed over.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-SHIGA-TENCHIJIN |
| Target | Shiga Prefecture (water leak risk project, via Tenchijin, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.25 |
| Type | Supply chain |
| Damage | Addresses and names for leak repairs in Hikone possibly leaked; scale undisclosed |
| Cause | Unauthorized access to the contractor's server; needless personal data was handed over |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- Personal data not needed for the project was mixed in, and the prefecture passed it on unnoticed. [Official]
- The contractor's cloud storage could be viewed and copied for a time. Actual copying is unconfirmed. [Official]

## 2. Attack Techniques

- The contractor's server was breached first. The method and timing are undisclosed. [Official] ([Shiga Prefecture, possible leak in the water leak risk project (2026.12.25)](https://www.pref.shiga.lg.jp/dd00/press-release/36148.html))
- Where we looked: Shiga Prefecture release.

## 3. Prevention Checkpoints

- **Data hand-over:** Have two people check that name and address columns are removed first.

## References

- Shiga Prefecture, possible leak in the water leak risk project (2026.12.25): https://www.pref.shiga.lg.jp/dd00/press-release/36148.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
