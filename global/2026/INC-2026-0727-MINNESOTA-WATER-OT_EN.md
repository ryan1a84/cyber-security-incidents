# [Incident Record] 30+ Minnesota water utilities (USA)

> Summary: Simultaneous attack on OT systems of 30+ small Minnesota water utilities. One water treatment plant stopped; several switched to manual operation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0727-MINNESOTA-WATER-OT |
| Target | 30+ Minnesota water utilities (USA) |
| Category | Overseas |
| Occurred | 7.26 |
| Disclosed | 7.27 |
| Type | OT attack |
| Damage | OT attack on 30+ water utilities, water treatment plant temporarily stopped |
| Cause | Remote attack on OT systems, path and attacker undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On July 26–27, operational technology (OT) systems of 30+ local water utilities in Minnesota were attacked all at once [Reported]. The state IT agency (MNIT) activated a statewide incident response [Official].
- The City of Braham's water treatment plant stopped for a time and was restored, and others switched to manual operation due to equipment malfunctions.
- MNIT said there were no requests to restrict tap water use.

## 2. Attack Techniques

- On July 26–27 there was a "coordinated attack" targeting OT systems of more than 30 local water utilities. [Reported] ([BleepingComputer, Hackers target over 30 Minnesota water utilities in coordinated OT attack (2026.07)](https://bleepingcomputer.com/news/security/hackers-target-over-30-minnesota-water-utilities-in-coordinated-ot-attack))
- The City of Braham attributed the plant shutdown to "an attack on computerized operating systems by an unidentified attacker." [Official] ([BleepingComputer, Hackers target over 30 Minnesota water utilities in coordinated OT attack (2026.07)](https://bleepingcomputer.com/news/security/hackers-target-over-30-minnesota-water-utilities-in-coordinated-ot-attack))
- The attacker has not been identified. CISA and others issued recommendations to separate critical OT systems from external networks. [Reported] ([BleepingComputer, Hackers target over 30 Minnesota water utilities in coordinated OT attack (2026.07)](https://bleepingcomputer.com/news/security/hackers-target-over-30-minnesota-water-utilities-in-coordinated-ot-attack))
- There are reports suspecting Iran-linked CyberAv3ngers, but no official confirmation. [Reported] ([CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.08)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026))
- Where we looked: BleepingComputer, CM-Alliance July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First find and close any internet-exposed HMIs, PLCs and remote access paths.
- **OT separation:** As CISA recommends, separate critical control systems from business networks and the internet, and manage remote access separately.
- **Manual operation:** Regularly rehearse procedures for switching to manual operation even if control systems stop.

## References

- BleepingComputer, Hackers target over 30 Minnesota water utilities in coordinated OT attack (2026.7.29): https://bleepingcomputer.com/news/security/hackers-target-over-30-minnesota-water-utilities-in-coordinated-ot-attack
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
