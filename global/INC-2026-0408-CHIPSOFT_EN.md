# [Incident Record] ChipSoft (medical software supplier, Netherlands)

> Summary: Ransomware at a medical software supplier used by 70% of hospitals. Patient data of cloud customers stolen; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0408-CHIPSOFT |
| Target | ChipSoft (medical software supplier, Netherlands) |
| Category | Overseas |
| Occurred | 4.7 |
| Disclosed | 4.8 |
| Type | Ransomware |
| Damage | Hospital and clinic integrations suspended; patient data of cloud customers stolen |
| Cause | Ransomware; intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- ChipSoft, the electronic health record (HiX) supplier used by about 70% of Dutch hospitals, was hit by ransomware; hospitals cut their integrations, and patient care data of customers of the cloud-based HiX 365 was stolen [Official/Reported]. Healthcare security center Z-CERT said critical care did not stop [Reported].

## 2. Attack Techniques

- On April 7, Z-CERT notified healthcare institutions of the incident and advised them to cut VPN connections with ChipSoft and monitor traffic. [Reported] ([NL Times, Ransomware attack on company that manages Dutch hospitals' patient files (2026.4.8)](https://nltimes.nl/2026/04/08/ransomware-attack-company-manages-dutch-hospitals-patient-files))
- ChipSoft disconnected Zorgportaal, HiX Mobile and Zorgplatform and began phased recovery and issuing new login credentials. [Official] ([The Record, Dutch hospitals face disruptions after ransomware attack on software provider ChipSoft (2026.4.9)](https://therecord.media/chipsoft-ransomware-attack-disrupts-dutch-hospitals))
- 11 hospitals temporarily disconnected from ChipSoft software. [Reported] ([The Record, Dutch hospitals face disruptions after ransomware attack on software provider ChipSoft (2026.4.9)](https://therecord.media/chipsoft-ransomware-attack-disrupts-dutch-hospitals))
- It later confirmed that patient care data of general practitioners, rehabilitation institutions and the Rotterdam Eye Hospital using cloud-based HiX 365 was stolen, and 66 breach notifications were filed with the supervisory authority. [Official] ([DutchNews, Patient medical data stolen in Chipsoft ransomware attack (2026.4.17)](https://www.dutchnews.nl/2026/04/patient-medical-data-stolen-in-chipsoft-ransomware-attack/))
- The intrusion method and vulnerability type are undisclosed
- Where we looked: NL Times, The Record, DutchNews reports

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the medical software supplier's remote support VPN and admin account paths.
- **Separating customer integrations:** Split VPN and integration accounts per customer and keep an inventory so they can be cut immediately when the supplier is breached.

## References

- NL Times, Ransomware attack on company that manages Dutch hospitals' patient files (2026.4.8): https://nltimes.nl/2026/04/08/ransomware-attack-company-manages-dutch-hospitals-patient-files
- The Record, Dutch hospitals face disruptions after ransomware attack on software provider ChipSoft (2026.4.9): https://therecord.media/chipsoft-ransomware-attack-disrupts-dutch-hospitals
- DutchNews, Patient medical data stolen in Chipsoft ransomware attack (2026.4.17): https://www.dutchnews.nl/2026/04/patient-medical-data-stolen-in-chipsoft-ransomware-attack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
