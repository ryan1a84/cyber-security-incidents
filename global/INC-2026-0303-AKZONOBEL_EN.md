# [Incident Record] AkzoNobel US site (Netherlands)

> Summary: Breach of one US site of the paint maker; Anubis ransomware group released data. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0303-AKZONOBEL |
| Target | AkzoNobel US site (Netherlands) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.3 |
| Type | Ransomware |
| Damage | Breach of one US site; Anubis claims theft of 170GB |
| Cause | Ransomware breach, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Dutch paint giant AkzoNobel confirmed a cyberattack on one US site on March 3 [Official].
- The company said the incident was limited to that site and had already been contained [Official]. The Anubis ransomware group claimed to have stolen about 170GB [Claimed].

## 2. Attack Techniques

- The company said the breach was limited to one site and that it would notify those affected. [Official] ([BleepingComputer, Paint maker giant AkzoNobel confirms cyberattack on US site (2026.3)](https://www.bleepingcomputer.com/news/security/paint-maker-giant-akzonobel-confirms-cyberattack-on-us-site/))
- Anubis claimed to have taken about 170,000 files, including customer contracts, passport scans and technical specifications, and released some of them. [Claimed] ([BleepingComputer, Paint maker giant AkzoNobel confirms cyberattack on US site (2026.3)](https://www.bleepingcomputer.com/news/security/paint-maker-giant-akzonobel-confirms-cyberattack-on-us-site/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BleepingComputer report, Check Point weekly threat report of March 9.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking external remote access (VPN/RDP) and administrator accounts in site-level networks.
- **Site segmentation:** Segment networks so that a breach at one site does not spread to headquarters or other plants.

## References

- BleepingComputer, Paint maker giant AkzoNobel confirms cyberattack on US site (2026.3.3): https://www.bleepingcomputer.com/news/security/paint-maker-giant-akzonobel-confirms-cyberattack-on-us-site/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
