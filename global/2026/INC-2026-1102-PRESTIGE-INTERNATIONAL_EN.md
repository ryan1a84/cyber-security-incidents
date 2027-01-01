# [Incident Record] Prestige International (roadside assistance outsourcing, PN2 system, Japan)

> Summary: About 10.622 million people: roadside service users, employees, partner contacts. Program flaw in internet-facing business servers exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1102-PRESTIGE-INTERNATIONAL |
| Target | Prestige International (roadside assistance outsourcing, PN2 system, Japan) |
| Category | Overseas |
| Occurred | 10.29 |
| Disclosed | 11.02 |
| Type | Data leak |
| Damage | About 10.622 million people: roadside service users, employees, partner contacts |
| Cause | Program flaw in internet-facing business servers exploited |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 10.29–10.30: Data left the PremierNet2 (PN2) servers run by a subsidiary. Access was cut on 10.30. [Official]
- The first report on 11.02 said up to about 5.5 million. On 12.28 a new counting method set it at about 10.622 million. It is not a new intrusion. [Official]
- Client names were not given. Zurich Insurance separately reported about 241,000 records, with duplicates. [Reported]

## 2. Attack Techniques

- A program flaw in some internet-facing servers was exploited. The type is undisclosed. [Official] ([Prestige International, Third report on PN2 breach (2026.12.28)](https://www.prestigein.com/Portals/0/pdf/NEWS/news_20261228_01.pdf))
- Where we looked: Company third report, Business+IT.

## 3. Prevention Checkpoints

- **Business systems:** Take staff-only systems off the internet and allow only VPN or fixed IPs.
- **Insurers:** Set retention for customer data given to roadside vendors and verify deletion.
- **Counting:** Count people who can be identified from address or phone alone.

## References

- Prestige International, Third report on PN2 breach (2026.12.28): https://www.prestigein.com/Portals/0/pdf/NEWS/news_20261228_01.pdf
- Business+IT, Count set at about 10.62 million (2026.12.28): https://www.sbbit.jp/article/cont1/189759

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
