# [Incident Record] Campus France (France Alumni platform, via technical provider, France)

> Summary: Names, birth dates, contacts and password hashes; number undisclosed (about 687,000 members in all). Technical provider's systems compromised.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-CAMPUS-FRANCE-ALUMNI |
| Target | Campus France (France Alumni platform, via technical provider, France) |
| Category | Overseas |
| Occurred | 12.17 |
| Disclosed | 12.23 |
| Type | Supply chain |
| Damage | Names, birth dates, contacts and password hashes; number undisclosed (about 687,000 members in all) |
| Cause | Technical provider's systems compromised |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.17 to 12.20: Personal data was taken from the platform. It was taken offline on 12.19. [Official]
- It was reported to the CNIL on 12.23 and made public on 12.28 when service returned. [Official]
- No bank data was found. For many members only name and birth date are affected. [Official]

## 2. Attack Techniques

- The attack went through the technical provider's systems. The provider's name and the flaw type are undisclosed. [Official] ([Campus France, France Alumni security incident notice (2026.12.28)](https://www.campusfrance.org/fr/incident-de-securite-france-alumni-information-sur-vos-donnees-personnelles))
- Where we looked: Campus France notice, FrenchBreaches.

## 3. Prevention Checkpoints

- **Providers:** Open provider accounts only during work and block direct access to the member database.
- **Members:** Change reused passwords on other services.

## References

- Campus France, France Alumni security incident notice (2026.12.28): https://www.campusfrance.org/fr/incident-de-securite-france-alumni-information-sur-vos-donnees-personnelles
- FrenchBreaches, France Alumni member data leak (2026.12.28): https://frenchbreaches.com/alertes/campus-france-alumni-cyberattaque-fuite-donnees-my7oghi2xfkkncps79

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
