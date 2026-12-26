# [Incident Record] US Department of State (internal systems, USA)

> Summary: Some systems taken offline, data access unconfirmed. Response to NemesIIS disclosure, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-US-STATE-DEPT-SYSTEMS |
| Target | US Department of State (internal systems, USA) |
| Category | Overseas |
| Occurred | 12.17 |
| Disclosed | 12.17 |
| Type | Service outage |
| Damage | Some systems taken offline, data access unconfirmed |
| Cause | Response to NemesIIS disclosure, intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The US State Department took some systems offline on December 17 while investigating a "potential security incident". Reuters, which saw an internal memo, said the incident response team is on the case. [Reported]
- The department did not say which systems were affected or whether sensitive data was accessed, and its spokesperson stopped short of confirming a cyberattack. [Reported]
- Any link to the breach of its SHIFTS file transfer system earlier in the month, which blocked payments to foreign vendors, is unconfirmed. [Reported]

## 2. Attack Techniques

- A spokesperson tied the action to the disclosure of the NemesIIS flaw in Microsoft software but did not confirm it was used in a breach. [Reported] ([Newsmax Wires(Yahoo News), State Dept Takes Systems Offline Over Suspected Cyber Breach (2026.12)](https://www.yahoo.com/news/us/articles/state-dept-takes-systems-offline-003723986.html))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([Newsmax Wires(Yahoo News), State Dept Takes Systems Offline Over Suspected Cyber Breach (2026.12)](https://www.yahoo.com/news/us/articles/state-dept-takes-systems-offline-003723986.html))
- Where we looked: Newsmax Wires(Yahoo News).

## 3. Prevention Checkpoints

- **Check for NemesIIS:** Inventory and patch internet-facing IIS servers and hunt pre-patch logs for compromise. (based on inferred path)
- **Isolate file transfer:** Keep systems that exchange files with outside vendors in a zone apart from the internal network.

## References

- Newsmax Wires(Yahoo News), State Dept Takes Systems Offline Over Suspected Cyber Breach (2026.12.18): https://www.yahoo.com/news/us/articles/state-dept-takes-systems-offline-003723986.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
