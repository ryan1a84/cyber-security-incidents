# [Incident Record] Crédit Mutuel Arkéa (France)

> Summary: Over about EUR 100 million transferred out of the group's own accounts (reported). The group's own accounts accessed via a third-party service provider's platform.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1104-CM-ARKEA |
| Target | Crédit Mutuel Arkéa (France) |
| Category | Overseas |
| Occurred | Early November (over several days) |
| Disclosed | 11.4 |
| Type | Theft of funds |
| Damage | Over about EUR 100 million transferred out of the group's own accounts (reported) |
| Cause | The group's own accounts accessed via a third-party service provider's platform |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- French banking group Crédit Mutuel Arkéa said money was taken from the group's own accounts in an attack through a third-party provider's platform [Official].
- There is no official figure; regarding reports of over EUR 100 million (Le Télégramme: about EUR 118 million), the company said the magnitude was correct [Reported]. Customer accounts were not affected.

## 2. Attack Techniques

- The attacker used a third-party service provider's platform to access the group's own accounts, not customer accounts. [Official] ([Clubic, Cyberattack on Crédit Mutuel Arkéa: more than 100 million euros diverted via a service provider (2026.11)](https://www.clubic.com/actualite-637615-fortuneo-victime-d-une-fraude-les-clients-a-l-abri-mais-des-millions-d-euros-auraient-ete-detournes.html))
- According to investigator ZachXBT, the funds were moved out over several days through multiple cryptocurrency exchange accounts as stablecoins. [Reported] ([Clubic, Cyberattack on Crédit Mutuel Arkéa: more than 100 million euros diverted via a service provider (2026.11)](https://www.clubic.com/actualite-637615-fortuneo-victime-d-une-fraude-les-clients-a-l-abri-mais-des-millions-d-euros-auraient-ete-detournes.html))
- Some outlets pointed to the online bank Fortuneo as the entry point, but Arkéa denied it. [Reported] ([Clubic, Cyberattack on Crédit Mutuel Arkéa: more than 100 million euros diverted via a service provider (2026.11)](https://www.clubic.com/actualite-637615-fortuneo-victime-d-une-fraude-les-clients-a-l-abri-mais-des-millions-d-euros-auraient-ete-detournes.html))

## 3. Prevention Checkpoints

- **Vendor-linked transfers:** Put amount limits and dual approval on transfers from the organization's own accounts initiated from external provider platforms.
- **Anomalous transfer detection:** Catch repeated transfers over several days and remittances to cryptocurrency exchanges in real time.

## References

- Clubic, Cyberattack on Crédit Mutuel Arkéa: more than 100 million euros diverted via a service provider (2026.11.4): https://www.clubic.com/actualite-637615-fortuneo-victime-d-une-fraude-les-clients-a-l-abri-mais-des-millions-d-euros-auraient-ete-detournes.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
