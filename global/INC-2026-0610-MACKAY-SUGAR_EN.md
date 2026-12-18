# [Incident Record] Mackay Sugar (Australia)

> Summary: Ransomware halted 2 sugar mills, sugarcane harvest put on hold. The Gentlemen claimed responsibility.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0610-MACKAY-SUGAR |
| Target | Mackay Sugar (Australia) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.10 |
| Type | Ransomware |
| Damage | 2 sugar mills halted, raw material supply and logistics systems paralyzed |
| Cause | Ransomware infection, intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Australia's second-largest sugar producer Mackay Sugar announced on June 10 that some operations were halted by a cybersecurity incident [Official].
- 2 of its 3 Queensland mills were affected, and it asked growers to stop harvesting during harvest season [Reported].
- On June 15, ransomware group The Gentlemen listed the company on its leak site [Claimed].

## 2. Attack Techniques

- On June 12 the company said "some operations have resumed in a controlled manner, but core raw material (sugarcane) supply and logistics systems are being restored". [Official] ([SecurityWeek, Ransomware attack shuts down mills of Australia's second-largest sugar producer (2026.6)](https://www.securityweek.com/ransomware-attack-shuts-down-mills-of-australias-second-largest-sugar-producer/))
- One mill resumed crushing manually only for cane harvested before the incident and is not accepting new cane. [Reported] ([SecurityWeek, Ransomware attack shuts down mills of Australia's second-largest sugar producer (2026.6)](https://www.securityweek.com/ransomware-attack-shuts-down-mills-of-australias-second-largest-sugar-producer/))
- The Gentlemen (Microsoft designation Storm-2697) claimed the attack but has not yet published data. Whether it reached control (OT) systems is unclear. [Reported] ([SecurityWeek, Ransomware attack shuts down mills of Australia's second-largest sugar producer (2026.6)](https://www.securityweek.com/ransomware-attack-shuts-down-mills-of-australias-second-largest-sugar-producer/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: SecurityWeek (citing company notices of 6.10, 6.12, 6.15), ABC and Cyber Daily search results.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing externally exposed remote access devices and IT administrator accounts.
- **Switching to manual:** If raw material intake and logistics are tied to IT systems, the mill stops. Rehearse manual procedures in advance for peak season.
- **IT/OT separation:** Keep a separate boundary zone so business network infections do not spread to the control network.

## References

- SecurityWeek, Ransomware attack shuts down mills of Australia's second-largest sugar producer (2026.6.15): https://www.securityweek.com/ransomware-attack-shuts-down-mills-of-australias-second-largest-sugar-producer/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
