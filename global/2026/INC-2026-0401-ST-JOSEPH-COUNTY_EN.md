# [Incident Record] St. Joseph County (Indiana, USA)

> Summary: Breach via an outside vendor's fax server confirmed. Iran-linked group claims theft of 2TB.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0401-ST-JOSEPH-COUNTY |
| Target | St. Joseph County (Indiana, USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.1 |
| Type | Data leak |
| Damage | Theft of 2TB of county data claimed; breach confirmed |
| Cause | Breach via an outside vendor's fax server; claimed by Iran-linked Handala |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Handala, known to be linked to the Iranian government, claimed to have stolen about 2TB of data from St. Joseph County, Indiana [Claimed]. The county acknowledged the breach and said it was related to a fax server operated by an outside vendor [Reported].

## 2. Attack Techniques

- On April 1, Handala claimed the county data breach, and local media reported it the same day. [Reported] ([BlackFog, The State of Ransomware: April 2026 (2026.4 roundup)](https://blackfog.com/the-state-of-ransomware-april-2026))
- The county explained that the breach was connected to a third-party vendor's fax server. [Reported] ([BlackFog, The State of Ransomware: April 2026 (2026.4 roundup)](https://blackfog.com/the-state-of-ransomware-april-2026))
- How the fax server was breached and the scope of data actually exfiltrated were not disclosed. [Reported] ([BlackFog, The State of Ransomware: April 2026 (2026.4 roundup)](https://blackfog.com/the-state-of-ransomware-april-2026))

## 3. Prevention Checkpoints

- **Outside vendor equipment:** Put outsourced equipment such as fax and print servers on the asset inventory and separate it from the internal network. (based on inferred path)
- **Outsourced processor access:** Regularly review vendor accounts and remote access paths and detect bulk exfiltration. (based on inferred path)

## References

- BlackFog, The State of Ransomware: April 2026 (2026.4 roundup): https://blackfog.com/the-state-of-ransomware-april-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
