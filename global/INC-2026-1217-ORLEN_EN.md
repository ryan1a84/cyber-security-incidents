# [Incident Record] Orlen (oil and energy, Poland)

> Summary: Card payments and fuel supply disrupted, gas trading halted. Ransomware on part of its infrastructure, entry path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-ORLEN |
| Target | Orlen (oil and energy, Poland) |
| Category | Overseas |
| Occurred | 12.17 |
| Disclosed | 12.17 |
| Type | Ransomware |
| Damage | Card payments and fuel supply disrupted, gas trading halted |
| Cause | Ransomware on part of its infrastructure, entry path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On Dec 17 ransomware hit Orlen, Poland's largest oil company; some stations took cash only, and stations in Lithuania and the Czech wholesale business were affected. [Reported]
- It paused gas trading on the Polish Power Exchange and cut the Płock refinery off from IT systems to run it in island mode. [Reported]
- All fuel depots were back by Dec 18. Attribution is unconfirmed; a spokesperson said it was likely "from the East". [Reported]

## 2. Attack Techniques

- Ransomware was used on part of the infrastructure, and the company disconnected the refinery from IT to contain it. [Reported] ([Dark Reading, Hackers Hit 2 Polish Energy Companies, Cause Disruption (2026.12)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-hit-2-polish-energy-companies-disruption))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([Dark Reading, Hackers Hit 2 Polish Energy Companies, Cause Disruption (2026.12)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-hit-2-polish-energy-companies-disruption))
- Where we looked: Dark Reading, Security Affairs.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, cut internet-facing admin pages and remote access, and rehearse network isolation.
- **Segment operations:** Separate payment, logistics and production systems from office IT so core services keep running when office systems are shut down.
- **Offline backups:** Keep offline backups with tested recovery and a manual fallback so work continues after encryption.

## References

- Dark Reading, Hackers Hit 2 Polish Energy Companies, Cause Disruption (2026.12.18): https://www.darkreading.com/cyberattacks-data-breaches/hackers-hit-2-polish-energy-companies-disruption
- Security Affairs, Poland's Energy Sector Faces Another Cyberattack, One Year After DynoWiper (2026.12.17): https://securityaffairs.com/205799/security/polands-energy-sector-faces-another-cyberattack-one-year-after-dynowiper.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
