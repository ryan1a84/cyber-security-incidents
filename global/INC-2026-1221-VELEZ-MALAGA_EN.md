# [Incident Record] City of Vélez-Málaga (city website, Spain)

> Summary: Malicious code on the site; about a month offline; data access unconfirmed. Malicious code planted through a server flaw.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-VELEZ-MALAGA |
| Target | City of Vélez-Málaga (city website, Spain) |
| Category | Overseas |
| Occurred | 11.2 |
| Disclosed | 12.21 |
| Type | Web defacement |
| Damage | Malicious code on the site; about a month offline; data access unconfirmed |
| Cause | Malicious code planted through a server flaw |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- A site file was altered on 11.2. The city learned of it from a social media post on 11.16 and took the site down. [Reported]
- The site returned on 12.15 and details came on 12.21. iPhone users who visited from 11.2 to 11.16 were told to update iOS. [Reported]

## 2. Attack Techniques

- The attackers entered through a server flaw and planted malicious code. The flaw was later fixed. [Reported] ([AxarquíaPlus, Vélez-Málaga restores website (2026.12.21)](https://www.axarquiaplus.es/el-ayuntamiento-de-velez-malaga-restablece-su-pagina-web-tras-el-ciberataque-detectado-el-pasado-mes-de-noviembre/))
- Where we looked: AxarquíaPlus.

## 3. Prevention Checkpoints

- **Change monitoring:** Alert on site file changes at once. This went unnoticed for two weeks.

## References

- AxarquíaPlus, Vélez-Málaga restores website (2026.12.21): https://www.axarquiaplus.es/el-ayuntamiento-de-velez-malaga-restablece-su-pagina-web-tras-el-ciberataque-detectado-el-pasado-mes-de-noviembre/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
