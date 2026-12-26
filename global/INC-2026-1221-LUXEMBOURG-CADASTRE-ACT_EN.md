# [Incident Record] Luxembourg Land Registry and Topography (ACT)

> Summary: National geoportal, cadastral extracts, positioning service down. Malicious act on servers, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-LUXEMBOURG-CADASTRE-ACT |
| Target | Luxembourg Land Registry and Topography (ACT) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.21 |
| Type | Service outage |
| Damage | National geoportal, cadastral extracts, positioning service down |
| Cause | Malicious act on servers, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Systems of Luxembourg's cadastre and topography administration (ACT) were attacked, and the national geoportal and services relying on it have been down since around Dec 21. [Official]
- Online cadastral extracts, the SPSLux positioning service and official surveying are also halted. Land register extracts are issued only at the counter. [Official]
- The government's cyber risk cell CERC met on Dec 22; services will return gradually. Nothing is said about data exposure. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([Government of Luxembourg, CERC meeting: ACT services remain heavily affected (2026.12)](https://gouvernement.lu/fr/actualites/toutes_actualites/communiques/2026/12-decembre/23-cerc-act.html))
- Where we looked: Government of Luxembourg release.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, cut internet-facing admin pages and remote access, and rehearse network isolation.
- **Fallback channel:** Decide in advance on temporary channels and deadline extensions for when online services go down.
- **Map dependencies:** For services others rely on, such as maps and positioning, keep a dependency list and a read-only standby.

## References

- Government of Luxembourg, CERC meeting: ACT services remain heavily affected (2026.12.23): https://gouvernement.lu/fr/actualites/toutes_actualites/communiques/2026/12-decembre/23-cerc-act.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
