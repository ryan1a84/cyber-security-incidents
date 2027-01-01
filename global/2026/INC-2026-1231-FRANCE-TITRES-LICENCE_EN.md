# [Incident Record] France Titres (driving licence application system, France)

> Summary: Online driving licence applications suspended nationwide; no data taken, per the Interior Ministry. Intrusion into the agency's information system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-FRANCE-TITRES-LICENCE |
| Target | France Titres (driving licence application system, France) |
| Category | Overseas |
| Occurred | suspended 12.30 |
| Disclosed | 12.31 |
| Type | Service outage |
| Damage | Online driving licence applications suspended nationwide; no data taken, per the Interior Ministry |
| Cause | Intrusion into the agency's information system; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- Evening of 12.30: Licence applications were suspended as a precaution. [Reported]
- 12.31: The interior minister confirmed an intrusion and said no data was taken. [Reported]
- No link to the April leak of 11.7 million accounts (INC-2026-0420-FRANCE-TITRES) is established. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Cyberattaque.org, new ANTS cyberattack confirmed (French) (2026.12.31)](https://www.cyberattaque.org/ants-une-nouvelle-cyberattaque-confirmee-les-demandes-de-permis-de-conduire-suspendues/))
- Where we looked: Cyberattaque.org. The Franceinfo article did not open.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Recheck accounts, tokens and integration keys left from the April breach.
- **Segmentation:** Separate ID, licence and vehicle services so one can be cut alone.

## References

- Cyberattaque.org, new ANTS cyberattack confirmed (French) (2026.12.31): https://www.cyberattaque.org/ants-une-nouvelle-cyberattaque-confirmee-les-demandes-de-permis-de-conduire-suspendues/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
