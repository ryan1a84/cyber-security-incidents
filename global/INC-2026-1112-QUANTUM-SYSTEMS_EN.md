# [Incident Record] Quantum Systems (German military drones) (Germany)

> Summary: Malware in a ground control software update, Bundeswehr drone operations suspended as a precaution. Malware inserted into a vendor update (QBase), intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1112-QUANTUM-SYSTEMS |
| Target | Quantum Systems (German military drones) (Germany) |
| Category | Overseas |
| Occurred | Detected late October |
| Disclosed | 11.12 |
| Type | Supply chain |
| Damage | Malware in a ground control software update, Bundeswehr drone operations suspended as a precaution |
| Cause | Malware inserted into a vendor update (QBase), intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- German drone maker Quantum Systems said it detected an attack in late October and reported it to the authorities [Official].
- Malware got into an update for the ground control software QBase, and the Bundeswehr halted drone operations as a precaution before resuming them [Reported].

## 2. Attack Techniques

- According to Der Spiegel, the malicious update reached the servers of the Bundeswehr and other customers but did not infect the drones themselves. [Reported] ([The Register, Quantum Systems drones back in the air after malware scare (2026.11)](https://www.theregister.com/security/2026/11/13/quantum-systems-drones-back-in-the-air-after-malware-scare/5309658))
- The company said the Bundeswehr was the only customer to halt operations and that aircraft worldwide were operating normally. [Official] ([The Register, Quantum Systems drones back in the air after malware scare (2026.11)](https://www.theregister.com/security/2026/11/13/quantum-systems-drones-back-in-the-air-after-malware-scare/5309658))
- How the malware got into the update distribution process was not disclosed. [Reported] ([The Register, Quantum Systems drones back in the air after malware scare (2026.11)](https://www.theregister.com/security/2026/11/13/quantum-systems-drones-back-in-the-air-after-malware-scare/5309658))

## 3. Prevention Checkpoints

- **Update signing:** Sign ground control software updates with an offline key and verify signatures on the customer side.
- **Distribution servers:** Separate access accounts for build and distribution servers, and compare release file hashes against build output.
- **Customer side:** Military and public sector customers should first inspect updates in an isolated environment before applying them.

## References

- The Register, Quantum Systems drones back in the air after malware scare (2026.11.13): https://www.theregister.com/security/2026/11/13/quantum-systems-drones-back-in-the-air-after-malware-scare/5309658

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
