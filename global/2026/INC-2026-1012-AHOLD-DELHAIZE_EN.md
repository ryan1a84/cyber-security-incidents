# [Incident Record] Ahold Delhaize (Netherlands)

> Summary: Online ordering and delivery disrupted in the Netherlands and Belgium; some issues at US stores. Network security issue, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1012-AHOLD-DELHAIZE |
| Target | Ahold Delhaize (Netherlands) |
| Category | Overseas |
| Occurred | Just before 10.12 |
| Disclosed | 10.12 |
| Type | Service outage |
| Damage | Online ordering and delivery disrupted in the Netherlands and Belgium; some issues at US stores |
| Cause | Network security issue, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Retail group Ahold Delhaize said on October 12 that it took some systems down due to a network security issue [Official].
- Online ordering and delivery at Albert Heijn in the Netherlands and Delhaize in Belgium were affected, and issues were also reported at some US stores [Reported].

## 2. Attack Techniques

- The company said it took some systems offline while assessing and mitigating a security issue within its network. [Official] ([Ahold Delhaize, Ahold Delhaize takes precautionary measures following cybersecurity incident (2026.10)](https://newsroom.aholddelhaize.com/ahold-delhaize-takes-precautionary-measures-following-cybersecurity-incident/))
- It said there is no evidence of customer or employee data theft, and began a controlled restart starting with some systems. [Official] ([SecurityWeek, Cyberattack Prompts Grocery Giant Ahold Delhaize to Disconnect Systems (2026.10)](https://www.securityweek.com/cyberattack-prompts-ahold-delhaize-to-disconnect-systems/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: Ahold Delhaize newsroom, SecurityWeek, security media search. [Reported] ([SecurityWeek, Cyberattack Prompts Grocery Giant Ahold Delhaize to Disconnect Systems (2026.10)](https://www.securityweek.com/cyberattack-prompts-ahold-delhaize-to-disconnect-systems/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing connection paths between networks split by brand and country, and shared admin accounts.
- **Isolate impact:** Split systems so that one brand's shutdown does not halt online ordering in other countries.

## References

- Ahold Delhaize, Ahold Delhaize takes precautionary measures following cybersecurity incident (2026.10.12): https://newsroom.aholddelhaize.com/ahold-delhaize-takes-precautionary-measures-following-cybersecurity-incident/
- SecurityWeek, Cyberattack Prompts Grocery Giant Ahold Delhaize to Disconnect Systems (2026.10.13): https://www.securityweek.com/cyberattack-prompts-ahold-delhaize-to-disconnect-systems/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
