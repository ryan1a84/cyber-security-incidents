# [Incident Record] Munich Re (ERGO, MEAG) (Germany)

> Summary: Group's externally exposed systems shut down worldwide; ERGO and DKV sites down. Attack on multiple subsidiaries, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-MUNICH-RE |
| Target | Munich Re (ERGO, MEAG) (Germany) |
| Category | Overseas |
| Occurred | Week before 12.7 |
| Disclosed | 12.7 |
| Type | Service outage |
| Damage | Group's externally exposed systems shut down worldwide; ERGO and DKV sites down |
| Cause | Attack on multiple subsidiaries, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Reinsurer Munich Re said it detected attacks on multiple subsidiaries last week and took its externally exposed systems down worldwide [Official].
- Munich Re, ERGO and MEAG were affected; ERGO has about 35 million customers in 30 countries [Reported].

## 2. Attack Techniques

- The company said it detected and responded to cyberattacks on several group companies last week and took down all internet-exposed systems as a precaution. [Official] ([TechRadar, Insurance giant Munich Re faces disruptive attack, shuts down all internet-facing systems (2026.12)](https://www.techradar.com/pro/security/munich-re-faces-disruptive-attack-shuts-down-all-internet-facing-systems))
- Services are being restored in phases in order of business criticality. [Official] ([TechRadar, Insurance giant Munich Re faces disruptive attack, shuts down all internet-facing systems (2026.12)](https://www.techradar.com/pro/security/munich-re-faces-disruptive-attack-shuts-down-all-internet-facing-systems))
- The attack type was not disclosed, and whether it was ransomware is unconfirmed. Where we looked: TechRadar, security media search. [Reported] ([TechRadar, Insurance giant Munich Re faces disruptive attack, shuts down all internet-facing systems (2026.12)](https://www.techradar.com/pro/security/munich-re-faces-disruptive-attack-shuts-down-all-internet-facing-systems))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Manage externally exposed devices and remote access accounts that differ by subsidiary in a single inventory.
- **Shutdown plan:** Decide in advance on alternative channels to keep serving customers when externally exposed systems are taken down all at once.

## References

- TechRadar, Insurance giant Munich Re faces disruptive attack, shuts down all internet-facing systems (2026.12.9): https://www.techradar.com/pro/security/munich-re-faces-disruptive-attack-shuts-down-all-internet-facing-systems

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
