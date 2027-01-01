# [Incident Record] JETRO (customer registration page, Japan)

> Summary: Traces that 16,215 people’s names, emails, employers and mobile numbers were viewed. Unauthorized access to the registration page; cause undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-JETRO-CUSTOMER-PAGE |
| Target | JETRO (customer registration page, Japan) |
| Category | Overseas |
| Occurred | 11.15 |
| Disclosed | 12.10 |
| Type | Data breach |
| Damage | Traces that 16,215 people’s names, emails, employers and mobile numbers were viewed |
| Cause | Unauthorized access to the registration page; cause undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 11.15: The customer page was accessed. It was suspended and the case disclosed on 12.10. [Official]
- This is a separate announcement from the October website breach (INC-2026-1019-JETRO-WEBSITE). [Official]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([JETRO, Personal data leak from customer page (2026.12.10)](https://www.jetro.go.jp/news/announcement/2026/3e7313960ca231e7.html))
- Where we looked: JETRO announcement.

## 3. Prevention Checkpoints

- **Member pages:** Test whether another person’s ID returns data, and block sequential lookups. (based on inferred path)

## References

- JETRO, Personal data leak from customer page (2026.12.10): https://www.jetro.go.jp/news/announcement/2026/3e7313960ca231e7.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
