# [Incident Record] Adaptavist Group (Atlassian partner, UK)

> Summary: Breach under investigation. Theft of customer records and source code is the attacker's claim.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0421-ADAPTAVIST |
| Target | Adaptavist Group (Atlassian partner, UK) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.21 |
| Type | Data leak |
| Damage | Claimed theft of hundreds of thousands of customer records and source code |
| Cause | Breach claimed by The Gentlemen group, company investigating |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Atlassian app and consulting company Adaptavist Group said it is investigating a security incident [Reported]. The Gentlemen group claimed to have taken hundreds of thousands of customer records and source code [Claimed].

## 2. Attack Techniques

- On April 21, it was reported that Adaptavist confirmed it is investigating an incident. [Reported] ([BlackFog, The State of Ransomware: April 2026 (2026.4 roundup)](https://blackfog.com/the-state-of-ransomware-april-2026))
- The attacking group claimed to have taken hundreds of thousands of customer records and source code. [Claimed] ([BlackFog, The State of Ransomware: April 2026 (2026.4 roundup)](https://blackfog.com/the-state-of-ransomware-april-2026))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BlackFog April ransomware roundup (citing The Register).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking accounts that reach source repositories and customer DBs, and externally exposed services.
- **Reducing damage:** Detect bulk repository clones and customer data exports.

## References

- BlackFog, The State of Ransomware: April 2026 (2026.4 roundup): https://blackfog.com/the-state-of-ransomware-april-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
