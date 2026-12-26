# [Incident Record] French Interior Ministry (HESPERIS staff phone management system, France)

> Summary: Staff mailboxes, mostly administrative, accessed; extent under review. Malicious connections to the phone management system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-FRANCE-INTERIOR-HESPERIS |
| Target | French Interior Ministry (HESPERIS staff phone management system, France) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.24 |
| Type | Unauthorized access |
| Damage | Staff mailboxes, mostly administrative, accessed; extent under review |
| Cause | Malicious connections to the phone management system, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- France's Interior Ministry said on Dec 24 that there had been malicious connections to HESPERIS, which manages staff work phones. The national cybersecurity agency ANSSI raised the alert. [Official]
- The connections gave access to mailboxes. Most devices belong to administrative staff, and police and gendarmerie operational tools are not affected, the ministry said. [Official]
- The system was shut down and all certificates for the affected accounts were renewed. The Paris prosecutor opened an investigation and the CNIL was informed. [Official]

## 2. Attack Techniques

- The attacker reached staff mailboxes through the phone management system. [Official] ([Ministère de l'Intérieur, Découverte de connexions suspectes malveillantes à destination du système d'information de gestion (2026.12)](https://www.interieur.gouv.fr/actualites/communiques-de-presse/decouverte-de-connexions-suspectes-malveillantes-a-destination-du-systeme-dinformation-de-gestion))
- How the system was entered and what data was viewed are still being investigated and are undisclosed. [Official] ([Ministère de l'Intérieur, Découverte de connexions suspectes malveillantes à destination du système d'information de gestion (2026.12)](https://www.interieur.gouv.fr/actualites/communiques-de-presse/decouverte-de-connexions-suspectes-malveillantes-a-destination-du-systeme-dinformation-de-gestion))
- Where we looked: Ministry press release, La Libre (Belga). Le Monde and France 24 articles could not be opened.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, close the management pages of mobile device management (MDM) servers to the internet and confirm they are patched.
- **Separate mail access:** Require separate authentication and device checks for mail so that a compromised MDM does not open mailboxes.
- **Bulk certificate renewal:** Rehearse revoking and reissuing every certificate that the MDM has issued.

## References

- Ministère de l'Intérieur, Découverte de connexions suspectes malveillantes à destination du système d'information de gestion (2026.12.24): https://www.interieur.gouv.fr/actualites/communiques-de-presse/decouverte-de-connexions-suspectes-malveillantes-a-destination-du-systeme-dinformation-de-gestion
- La Libre(Belga), France: le ministère de l'Intérieur cible d'une nouvelle cyberattaque (2026.12.24): https://www.lalibre.be/dernieres-depeches/2026/12/24/france-le-ministere-de-linterieur-cible-dune-nouvelle-cyberattaque-UNU34UHTTVDRTFDXDPJRZXFO4M/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
