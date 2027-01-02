# [Incident Record] Lithuania e-government gateway VIISP (State Digital Solutions Agency, Lithuania)

> Summary: 2.9 million records on people and firms: names, birth dates, personal codes; some bank accounts and contacts. Entered via the Geological Survey's network and its inter-agency link.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-LITHUANIA-EGOV-GATEWAY |
| Target | Lithuania e-government gateway VIISP (State Digital Solutions Agency, Lithuania) |
| Category | Overseas |
| Occurred | 12.31 |
| Disclosed | 12.31 |
| Type | Data leak |
| Damage | 2.9 million records on people and firms: names, birth dates, personal codes; some bank accounts and contacts |
| Cause | Entered via the Geological Survey's network and its inter-agency link |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.31: Data was taken in an attack of up to about 30 minutes. The agency disclosed it that night. [Reported]
- 2027.1.1: The theft of 2.9 million records was confirmed. Passwords are not included. [Reported]
- The migration system also saw bulk queries, so some foreigners' ID codes may be exposed. [Reported]
- No link to the social insurance fund case two days earlier (INC-2026-1231-LITHUANIA-SODRA) was announced. [Reported]

## 2. Attack Techniques

- Attackers first entered the Geological Survey's network, then reached the gateway over its existing data link. [Reported] ([BreachNews, Lithuania Confirms Hackers Stole Data on 2.9 Million E-Government Users (2027.1.1)](https://breachnews.com/breaches/lithuania-e-government-data-breach/))
- Commands were created and run so fast that the agency suspects AI tools. The first flaw is undisclosed. [Reported] ([HOL, Lithuania e-government gateway breach (2027.1.1)](https://hol.org/blog/lithuania-viisp-gateway-breach))
- Where we looked: BreachNews, HOL, GSC Flashpoint.

## 3. Prevention Checkpoints

- **Agency links:** Set fields and hourly query limits per linked agency and cut the link when exceeded.
- **Small agencies:** Treat weaker linked agencies as entry points and audit them to the same standard.

## References

- BreachNews, Lithuania Confirms Hackers Stole Data on 2.9 Million E-Government Users (2027.1.1): https://breachnews.com/breaches/lithuania-e-government-data-breach/
- HOL, Lithuania e-government gateway breach (2027.1.1): https://hol.org/blog/lithuania-viisp-gateway-breach
- GSC Flashpoint, Lithuania E-Government Gateway Hacked (2027.1.1): https://www.gscentre.eu/post/flashpoint-lithuania-egov-gateway-breach-2026-12-31

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
