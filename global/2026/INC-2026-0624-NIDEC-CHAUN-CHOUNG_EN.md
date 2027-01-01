# [Incident Record] Nidec Chaun-Choung Technology (Nidec's Taiwanese subsidiary, Taiwan)

> Summary: Ransomware on Taiwanese subsidiary's servers; servers and network cut off. Blackfield demanded USD 2 million.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0624-NIDEC-CHAUN-CHOUNG |
| Target | Nidec Chaun-Choung Technology (Nidec's Taiwanese subsidiary, Taiwan) |
| Category | Overseas |
| Occurred | 6.22 |
| Disclosed | 6.24 |
| Type | Ransomware |
| Damage | Subsidiary servers encrypted; servers and network cut off |
| Cause | Ransomware infection; intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Some servers of the Taiwanese subsidiary of Japanese motor maker Nidec were hit by ransomware [Official].
- Nidec acknowledged a possible data leak but said no leak had been confirmed, and that the impact on production and shipments was under investigation [Official].
- Nidec's Vietnamese entity was also hit by ransomware in October 2024. It is a case of overseas subsidiaries being breached repeatedly [Reported].

## 2. Attack Techniques

- On June 24 Nidec announced that it had confirmed ransomware damage on some servers of Nidec Chaun-Choung Technology on June 22. [Official] ([BleepingComputer, Blackfield ransomware asks Nidec Corporation for $2 million ransom (2026.6)](https://www.bleepingcomputer.com/news/security/blackfield-ransomware-asks-nidec-corporation-for-2-million-ransom/))
- It took emergency measures to cut off the affected servers and network, and expected the attack not to spread to other group companies. [Official] ([BleepingComputer, Blackfield ransomware asks Nidec Corporation for $2 million ransom (2026.6)](https://www.bleepingcomputer.com/news/security/blackfield-ransomware-asks-nidec-corporation-for-2-million-ransom/))
- The Blackfield ransomware group claimed responsibility and demanded USD 2 million in exchange for deleting the data; BleepingComputer could not verify the samples. [Claimed] ([BleepingComputer, Blackfield ransomware asks Nidec Corporation for $2 million ransom (2026.6)](https://www.bleepingcomputer.com/news/security/blackfield-ransomware-asks-nidec-corporation-for-2-million-ransom/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Nidec 6.24 notice (cited by BleepingComputer), BleepingComputer.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review overseas subsidiaries' externally exposed servers and remote access devices against headquarters standards.
- **Subsidiary separation:** Segment in advance so that paths from subsidiary networks to headquarters and other entities can be cut off.

## References

- BleepingComputer, Blackfield ransomware asks Nidec Corporation for $2 million ransom (2026.6.30): https://www.bleepingcomputer.com/news/security/blackfield-ransomware-asks-nidec-corporation-for-2-million-ransom/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
