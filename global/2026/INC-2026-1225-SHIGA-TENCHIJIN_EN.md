# [Incident Record] Tenchijin (water leak risk contractor; Fukushima City, Shiga, Oita and others, Japan)

> Summary: Names and addresses possibly leaked, incl. up to 128,758 Fukushima City water users. Cloud credentials stolen via a subcontractor's server.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-SHIGA-TENCHIJIN |
| Target | Tenchijin (water leak risk contractor; Fukushima City, Shiga, Oita and others, Japan) |
| Category | Overseas |
| Occurred | 12.9 |
| Disclosed | 12.25 |
| Type | Supply chain |
| Damage | Names and addresses possibly leaked, incl. up to 128,758 Fukushima City water users |
| Cause | Cloud credentials stolen via a subcontractor's server |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Shiga Prefecture (12.25): Addresses and names for repairs in Hikone are covered. Personal data not needed for the project was mixed in, and the prefecture passed it on unnoticed. [Official]
- The contractor's cloud storage could be viewed and copied for a time. Actual copying is unconfirmed. [Official]
- 12.9 to 12.11: Tenchijin’s cloud storage was viewable from outside. It noticed abnormal access on 12.9 and revoked the credentials on 12.11. [Reported]
- Fukushima City (12.28): Up to 128,758 water users’ names and addresses, 129,055 records in all, duplicates included. [Reported]
- Oita Prefecture (12.28): Leak history with addresses, names and phone numbers possibly leaked; the count is under review. [Official]
- Shimonoseki (about 2,205 device numbers) and Fukuoka (8,515 repair locations) are also covered, without names. Over 120 water utilities have used the service. [Reported]
- Shizuoka City (12.28): 7,717 leak locations, 1,094 nearby residents' surnames and data on 12,590 business sites in a sewer study may have leaked. [Reported]

## 2. Attack Techniques

- A server of Morgenrot, which Tenchijin had contracted, was breached first. The attacker then entered Tenchijin’s server and took cloud credentials. [Reported] ([coki, Tenchijin unauthorized access summary (2026.12.28)](https://coki.jp/article/column/105126/))
- How the subcontractor’s server was first breached is undisclosed. [Official] ([Shiga Prefecture, possible leak in the water leak risk project (2026.12.25)](https://www.pref.shiga.lg.jp/dd00/press-release/36148.html))
- Where we looked: Shiga and Oita releases, mediadogs, coki. The Fukushima City release was not read directly.

## 3. Prevention Checkpoints

- **Data hand-over:** Have two people check that name and address columns are removed first.
- **Subcontracting:** Check what access subcontractors hold and whether access logs are kept.

## References

- Shiga Prefecture, possible leak in the water leak risk project (2026.12.25): https://www.pref.shiga.lg.jp/dd00/press-release/36148.html
- mediadogs, Up to 128,758 Fukushima water users possibly leaked (2026.12.28): https://mediadogs.jp/2026/12/28/fukushima-water-data-leak-tenchijin/
- Oita Prefecture, Possible leak from unauthorized access (2026.12.28): https://www.pref.oita.jp/soshiki/13350/20261228.html
- coki, Tenchijin unauthorized access summary (2026.12.28): https://coki.jp/article/column/105126/
- Leak tracker, Shizuoka City and Tenchijin cloud storage (2026.12.28): https://jouhourouei.clipmaster.jp/cases/9cd8287d2d651b1d

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
