# [Incident Record] Thialf ice skating stadium (Thialf, Netherlands)

> Summary: Ransomware at the Netherlands' flagship ice skating stadium. Theft of internal documents and staff data claimed; reported as the work of The Gentlemen.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0724-THIALF |
| Target | Thialf ice skating stadium (Thialf, Netherlands) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.24 |
| Type | Ransomware |
| Damage | IT systems locked; theft of staff data and contracts claimed |
| Cause | Ransomware (The Gentlemen inferred), path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Thialf, the ice skating stadium in Heerenveen, confirmed to RTL Nieuws that it had been hit by a ransomware attack [Reported].
- The attacker demanded money in exchange for restoring IT systems and not publishing data, and Thialf said it was negotiating. Scheduled events will go ahead as planned.

## 2. Attack Techniques

- The attacker demanded money in exchange for restoring access to the stadium's IT systems and not publishing the stolen data. [Reported] ([NL Times, Thialf ice skating stadium hit by ransomware attack (2026.07)](https://nltimes.nl/2026/07/24/thialf-ice-skating-stadium-hit-ransomware-attack))
- The attacker claims to have taken internal documents, staff data and financial contracts. [Claimed] ([NL Times, Thialf ice skating stadium hit by ransomware attack (2026.07)](https://nltimes.nl/2026/07/24/thialf-ice-skating-stadium-hit-ransomware-attack))
- According to RTL Nieuws's investigation, it was the work of The Gentlemen, active since summer 2025, and Thialf is the eighth victim in the Netherlands. [Reported] ([NL Times, Thialf ice skating stadium hit by ransomware attack (2026.07)](https://nltimes.nl/2026/07/24/thialf-ice-skating-stadium-hit-ransomware-attack))
- Where we looked: NL Times, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking externally exposed remote access (VPN, RDP) and multi-factor authentication on admin accounts.
- **Backups:** Keep offline backups so event and booking operations can be saved even if IT systems are locked.

## References

- NL Times, Thialf ice skating stadium hit by ransomware attack (2026.7.24): https://nltimes.nl/2026/07/24/thialf-ice-skating-stadium-hit-ransomware-attack
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
