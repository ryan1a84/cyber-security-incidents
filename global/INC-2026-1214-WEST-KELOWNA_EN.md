# [Incident Record] City of West Kelowna (British Columbia, Canada)

> Summary: Mapping, permit and tax portals offline until January. AI tools breached internal network and app servers, flaw undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-WEST-KELOWNA |
| Target | City of West Kelowna (British Columbia, Canada) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.14 |
| Type | Unauthorized access |
| Damage | Mapping, permit and tax portals offline until January |
| Cause | AI tools breached internal network and app servers, flaw undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- West Kelowna, British Columbia, said on December 14 that its internal network and application servers were breached and the affected servers were shut down. [Reported]
- The mapping tool, development application system and online tax and utility accounts are down, with a return expected in January. Staff must run the normally automated bulk water station by hand. [Reported]
- As of December 24 no data compromise was found, and water, fire and police services are normal. [Reported]

## 2. Attack Techniques

- The city said AI tools were used to gain access to its internal network and application servers. It did not say which flaw or account was used. [Reported] ([Castanet, City of West Kelowna reports cyber security breach (2026.12)](https://www.castanet.net/edition/news-story-641084-101-.htm))
- Where we looked: Castanet, Castanet.

## 3. Prevention Checkpoints

- **Isolate app servers:** Place public servers such as mapping and permitting in a separate zone and limit their access inward.
- **Respond at machine speed:** AI-driven attacks can finish before people react, so block anomalous logins and lateral movement automatically.

## References

- Castanet, City of West Kelowna reports cyber security breach (2026.12.14): https://www.castanet.net/edition/news-story-641084-101-.htm
- Castanet, Some West Kelowna systems remain offline due to cyberattack (2026.12.24): https://www.castanet.net/edition/news-story-642182-101-.htm

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
