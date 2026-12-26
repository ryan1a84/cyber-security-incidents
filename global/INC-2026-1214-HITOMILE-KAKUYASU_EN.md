# [Incident Record] Hitomile (Kakuyasu Net Shopping liquor delivery, Japan)

> Summary: 1,291,116 accounts: names, birth dates, addresses, phone numbers, emails. Program flaw in the customer management system, missed by an earlier security test.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-HITOMILE-KAKUYASU |
| Target | Hitomile (Kakuyasu Net Shopping liquor delivery, Japan) |
| Category | Overseas |
| Occurred | 12.11 |
| Disclosed | 12.14 |
| Type | Data leak |
| Damage | 1,291,116 accounts: names, birth dates, addresses, phone numbers, emails |
| Cause | Program flaw in the customer management system, missed by an earlier security test |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The intrusion began at 20:40 on December 11, was detected at 22:27 and blocked by 22:47. The data left within about two hours. [Reported]
- Names, birth dates, gender, addresses, phone numbers and emails of 1,291,116 accounts leaked. Passwords, card and bank data were not included. [Reported]

## 2. Attack Techniques

- The attacker exploited a program flaw in the system that manages customer data. [Reported] ([TechnoEdge, Kakuyasu shopping site breached, 1.29 million accounts leaked, flaw missed in prior test (2026.12)](https://www.techno-edge.net/article/2026/12/15/6015.html))
- An external security firm ran a detailed test in July 2026 but did not find the flaw used this time. [Reported] ([TechnoEdge, Kakuyasu shopping site breached, 1.29 million accounts leaked, flaw missed in prior test (2026.12)](https://www.techno-edge.net/article/2026/12/15/6015.html))
- Where we looked: TechnoEdge.

## 3. Prevention Checkpoints

- **Test lookups by hand:** Manually test every member lookup for access-control flaws that scanners miss.
- **Cap bulk queries:** A million records can leave in two hours, so cap member lookups per hour and cut off automatically.

## References

- TechnoEdge, Kakuyasu shopping site breached, 1.29 million accounts leaked, flaw missed in prior test (2026.12.15): https://www.techno-edge.net/article/2026/12/15/6015.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
