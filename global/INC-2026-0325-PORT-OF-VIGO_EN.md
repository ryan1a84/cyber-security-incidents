# [Incident Record] Port Authority of Vigo (Spain)

> Summary: Digital logistics at a major Spanish fishing and cargo port halted by ransomware, forcing operations on paper. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0325-PORT-OF-VIGO |
| Target | Port Authority of Vigo (Spain) |
| Category | Overseas |
| Occurred | 3.24 |
| Disclosed | 3.25 |
| Type | Ransomware |
| Damage | Cargo management servers paralyzed; logistics coordination switched to manual work and paper |
| Cause | Ransomware (ransom demanded); path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Port of Vigo in Galicia, Spain was hit by a ransomware attack on March 24, halting digital services including cargo management servers [Official].
- Ship operations and cargo handling continued, but logistics coordination switched to manual work and paper documents [Reported].

## 2. Attack Techniques

- The attack was detected early on Tuesday, March 24, and the technical team isolated infected systems from external networks. [Reported] ([The Record, Ransomware at Spain's Port of Vigo (2026.3)](https://therecord.media/port-of-vigo-ransomware))
- The port authority confirmed there was a ransom demand; the amount and the attacking group were not revealed. [Official] ([The Record, Ransomware at Spain's Port of Vigo (2026.3)](https://therecord.media/port-of-vigo-ransomware))
- The port authority president said, "we will not restore connections until there is an absolute guarantee that there is no possibility of another attack." [Official] ([The Record, Ransomware at Spain's Port of Vigo (2026.3)](https://therecord.media/port-of-vigo-ransomware))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: The Record report, Check Point weekly threat report of March 30.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review external remote access to port operation systems and integration accounts of partner logistics companies.
- **Business continuity:** Maintain manual procedures that can run without the cargo management system, and offline backups.

## References

- The Record, Ransomware at Spain's Port of Vigo (2026.3.25): https://therecord.media/port-of-vigo-ransomware

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
