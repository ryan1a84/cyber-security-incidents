# [Incident Record] National Administration of Penitentiaries (ANP, Romania)

> Summary: Ransomware at the prison authority infected many PCs and servers. Website, VPN and visit booking suspended; inmate transfers halted.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0729-ROMANIA-PRISONS-ANP |
| Target | National Administration of Penitentiaries (ANP, Romania) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.29 |
| Type | Ransomware |
| Damage | Website, VPN and visit booking suspended, inmate transfers halted |
| Cause | Ransomware; intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Romania's National Administration of Penitentiaries (ANP) said on July 29 that it had been hit by a ransomware attack and had taken several digital services down as a precaution [Official].
- In the same month, Romania's National Agency for Cadastre and Land Registration (ANCPI) was also hit by ransomware.

## 2. Attack Techniques

- Several work PCs and servers were infected in the attack, and the affected devices were physically isolated. [Official] ([Romania Journal, Romania's prison authority hit by ransomware cyberattack (2026.07)](https://www.romaniajournal.ro/society-people/law-crime/romanias-prison-authority-hit-by-ransomware-cyberattack/))
- It stopped the website, IMS Web, the visit booking portal, the VPN between prison facilities and the inmate phone network, and also halted inmate transfers except for case-by-case exceptions. [Official] ([Romania Journal, Romania's prison authority hit by ransomware cyberattack (2026.07)](https://www.romaniajournal.ro/society-people/law-crime/romanias-prison-authority-hit-by-ransomware-cyberattack/))
- The source of the attack and whether data was leaked were not disclosed. [Reported] ([Romania Journal, Romania's prison authority hit by ransomware cyberattack (2026.07)](https://www.romaniajournal.ro/society-people/law-crime/romanias-prison-authority-hit-by-ransomware-cyberattack/))
- Where we looked: Romania Journal, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking patches on the inter-facility VPN devices and remote access accounts.
- **Network separation:** Divide access scope per facility so infection does not spread through the inter-facility VPN.

## References

- Romania Journal, Romania's prison authority hit by ransomware cyberattack (2026.7.29): https://www.romaniajournal.ro/society-people/law-crime/romanias-prison-authority-hit-by-ransomware-cyberattack/
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
