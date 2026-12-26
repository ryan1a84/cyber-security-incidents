# [Incident Record] Belgian Federal Public Service Finance (tax administration)

> Summary: About 600,000 names and postcodes; 27,000 addresses and accounts. Mass lookups with known register numbers, plus a 2020 file.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-BELGIUM-FPS-FINANCE |
| Target | Belgian Federal Public Service Finance (tax administration) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.18 |
| Type | Data leak |
| Damage | About 600,000 names and postcodes; 27,000 addresses and accounts |
| Cause | Mass lookups with known register numbers, plus a 2020 file |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Belgium's federal finance ministry said a cyberattack leaked names and postcodes of about 600,000 people. [Reported]
- For 27,000 of them a 2020 file was also breached, exposing addresses and bank account numbers. [Reported]
- The attack was stopped once detected, and people affected are being notified. [Reported]

## 2. Attack Techniques

- The attackers already held names and national register numbers and used them to obtain the linked names and postcodes. [Reported] ([TaxLive, Gegevens van 600.000 Belgen op straat na hack bij fiscus (2026.12)](https://www.taxlive.nl/nl/documenten/nieuws/gegevens-van-600000-belgen-op-straat-na-hack-bij-fiscus/))
- The lookup function apparently did not stop bulk requests. [Inferred] ([TaxLive, Gegevens van 600.000 Belgen op straat na hack bij fiscus (2026.12)](https://www.taxlive.nl/nl/documenten/nieuws/gegevens-van-600000-belgen-op-straat-na-hack-bij-fiscus/))
- Where we looked: TaxLive.

## 3. Prevention Checkpoints

- **Block bulk lookups:** Put per-account limits and sequential-lookup detection on query pages and APIs to stop automated harvesting.
- **Delete old data:** Set a retention limit and automatically delete records of closed accounts and ended contracts.
- **Control registry access:** Cap and purpose-check lookups made with partner certificates and accounts too.

## References

- TaxLive, Gegevens van 600.000 Belgen op straat na hack bij fiscus (2026.12.21): https://www.taxlive.nl/nl/documenten/nieuws/gegevens-van-600000-belgen-op-straat-na-hack-bij-fiscus/
- DH, FPS Finance hit by a cyberattack (French) (2026.12.18): https://www.dhnet.be/dernieres-depeches/2026/12/18/le-spf-finances-victime-dune-cyberattaque-3PQO6GI2A5H5FODECHTESSC4Q4/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
