# [Incident Record] CSG Forte (payment and billing processor, USA)

> Summary: Online payments for local taxes, utilities, rent and DISH disrupted for over a week. Systems taken offline after an attack said to involve AI, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-CSG-FORTE |
| Target | CSG Forte (payment and billing processor, USA) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.17 |
| Type | Service outage |
| Damage | Online payments for local taxes, utilities, rent and DISH disrupted for over a week |
| Cause | Systems taken offline after an attack said to involve AI, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Availability |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- From about December 17 the CSG Forte payment platform was down, stopping card payments, bank transfers and online bill pay. CSG took systems offline in response to a cyberattack and is working with the FBI. [Reported]
- Property tax payments in several Long Island towns, DC Water billing, rent platforms Buildium and Rentvine, and DISH were affected. Greensboro suspended water late fees and disconnections. [Reported]
- As of December 25 customers were being brought back in stages. The company has not said whether customer data was taken. [Official]

## 2. Attack Techniques

- CSG said it believes the attack was sophisticated and involved AI, but gave no evidence or detail on the role of AI. [Reported] ([Newsweek, CSG Forte cyberattack report (2026.12)](https://newsweek.com/csg-forte-cyberattack-christmas-12868184))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([Newsweek, CSG Forte cyberattack report (2026.12)](https://newsweek.com/csg-forte-cyberattack-christmas-12868184))
- Where we looked: CSG notice, Newsweek, Government Technology.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Organizations integrated with Forte should rotate API keys and merchant credentials and reconcile settlements for unusual transactions.
- **Second processor:** For payments with deadlines, such as taxes and utilities, prepare to switch to a second processor or in-person payment.
- **Late fee rule:** Set a rule in advance that pauses late fees and disconnections automatically during an outage.

## References

- CSG, CSG Service Update (2026.12.25): https://www.csgi.com/csg-service-update
- Newsweek, CSG Forte cyberattack report (2026.12.24): https://newsweek.com/csg-forte-cyberattack-christmas-12868184
- Government Technology, Cyber Attack Disrupts Water Bills in Greensboro, N.C. (2026.12.22): https://www.govtech.com/security/cyber-attack-disrupts-water-bills-in-greensboro-n-c

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
