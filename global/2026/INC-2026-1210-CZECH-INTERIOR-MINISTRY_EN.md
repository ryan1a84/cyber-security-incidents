# [Incident Record] Czech Interior Ministry (population register, ID and passport systems, Czech Republic)

> Summary: Population register, ID, passport, licence and criminal records down until Dec 12. Systems disconnected as a precaution after an attack, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-CZECH-INTERIOR-MINISTRY |
| Target | Czech Interior Ministry (population register, ID and passport systems, Czech Republic) |
| Category | Overseas |
| Occurred | 12.10 detected |
| Disclosed | 12.10 |
| Type | Service outage |
| Damage | Population register, ID, passport, licence and criminal records down until Dec 12 |
| Cause | Systems disconnected as a precaution after an attack, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The ministry detected a serious attack on the afternoon of December 10 and disconnected its systems to protect data. The population register, ID card, passport and driving licence services, and the criminal and offence registers stopped. [Reported]
- The interior minister announced on December 12 that core systems were back. Preliminary findings showed no leak of sensitive data, and the attacker is not identified. [Reported]
- On December 13 the ministry and fire service websites and some services for foreigners were still down. The prime minister said about 1,000 computers at migration offices needed reinstalling. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Novinky, Babiš criticizes NÚKIB chief after cyberattack (2026.12)](https://www.novinky.cz/clanek/domaci-babis-po-kybernetickem-utoku-tepe-sefa-nukib-40613581))
- Where we looked: Novinky, Around Prague.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the entry route is known, recheck admin accounts and remote access logs on restored systems first.
- **Segment services:** Separate migration, ID and criminal record services on the network so one attack does not force a full disconnect.
- **Fallback at counters:** Prepare a manual process so ID and passport counters can take urgent requests without the systems.

## References

- Novinky, Babiš criticizes NÚKIB chief after cyberattack (2026.12.13): https://www.novinky.cz/clanek/domaci-babis-po-kybernetickem-utoku-tepe-sefa-nukib-40613581
- Around Prague, Czech Interior Ministry Cyberattack: Services Restored (2026.12.13): https://aroundprague.cz/en/news/czech-republic/czech-interior-ministry-cyberattack-services-restored-babis-targets-nukib

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
