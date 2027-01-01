# [Incident Record] Romanian National Agency for Cadastre and Land Registration (ANCPI, Romania)

> Summary: Ransomware at the national cadastre and land registry agency. Part of the virtualization infrastructure encrypted and deleted; recovery timeline not set.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0728-ROMANIA-ANCPI |
| Target | Romanian National Agency for Cadastre and Land Registration (ANCPI, Romania) |
| Category | Overseas |
| Occurred | 7.14 |
| Disclosed | 7.28 |
| Type | Ransomware |
| Damage | Part of the virtualization infrastructure encrypted and deleted; registry operations disrupted |
| Cause | Ransomware; intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- In a July 28 press release, the Romanian government confirmed that the National Agency for Cadastre and Land Registration (ANCPI) was hit by a ransomware attack on July 14 [Official].
- Part of the virtualization infrastructure running applications was encrypted and deleted, and no timeline for full recovery was given.
- The disclosure date is based on the government confirmation report that was opened. ANCPI's first outage notice may be earlier.

## 2. Attack Techniques

- The July 14 ransomware attack affected part of the virtualization infrastructure hosting ANCPI applications. [Official] ([Romania Insider, Romanian cadastre agency hit by ransomware attack (2026.07)](https://www.romania-insider.com/romania-ransomware-attack-cadastre-agency-july-2026))
- Part of the agency's IT infrastructure was encrypted and deleted. [Official] ([Romania Insider, Romanian cadastre agency hit by ransomware attack (2026.07)](https://www.romania-insider.com/romania-ransomware-attack-cadastre-agency-july-2026))
- The government said the central cadastre DB holding real estate and property rights records was not damaged. [Official] ([Romania Insider, Romanian cadastre agency hit by ransomware attack (2026.07)](https://www.romania-insider.com/romania-ransomware-attack-cadastre-agency-july-2026))
- Where we looked: Romania Insider, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review accounts and external access paths that reach virtualization management consoles (vCenter, ESXi, etc.).
- **Backup separation:** Keep separate offline/immutable backups so recovery is possible even if the entire virtualization infrastructure is wiped.

## References

- Romania Insider, Romanian cadastre agency hit by ransomware attack (2026.7.28): https://www.romania-insider.com/romania-ransomware-attack-cadastre-agency-july-2026
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
