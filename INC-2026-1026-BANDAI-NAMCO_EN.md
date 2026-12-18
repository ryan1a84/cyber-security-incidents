# [Incident Record] Bandai Namco Group (반다이남코 그룹) (Japan)

> Summary: 346,000 Gundam Base people, etc. Breach of an outsourced email-delivery processor and a logistics subsidiary.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1026-BANDAI-NAMCO |
| Target | Bandai Namco Group (Japan) |
| Category | Overseas Game Company |
| Occurred | 10.26 |
| Disclosed | 10.26 |
| Type | - |
| Damage | 346,000 Gundam Base people, etc. |
| Cause | Breach of an outsourced email-delivery processor and a logistics subsidiary |
| Impact Scale | - |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Bandai Namco: email-delivery company Ymirlink (유미루링크), logistics subsidiary
- Single point of failure in a shared platform: a single breach of SEGA Fave's ALL.Net and Aime servers halted online features of arcade titles not only from SEGA but also from other companies, such as Bandai Namco's Taiko no Tatsujin, for more than two weeks [Official].

## 2. Attack Techniques

- A Ymirlink (Cuenote) employee confirmed unauthorized access in the early morning of October 16. [Official] ([SmartScope, Summary of companies affected by the Ymirlink data leak (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))
- The cause was exploitation of library and program vulnerabilities. [Reported] ([SmartScope, Summary of companies affected by the Ymirlink data leak (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))
- The attacker stole support and QA staff credentials and login sessions and logged in to other systems. [Reported] ([SmartScope, Summary of companies affected by the Ymirlink data leak (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))
- The attacker exported DBs with malware and also attempted authentication to other systems. [Reported] ([SmartScope, Summary of companies affected by the Ymirlink data leak (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))
- As of the second report, the scope of damage grew to 49 systems and a cumulative 51.62 million records. [Official] ([SmartScope, Summary of companies affected by the Ymirlink data leak (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))
- For 346,000 Gundam Base member records, emails and internal identifiers used for ID management were leaked. [Official] ([SmartScope, Summary of companies affected by the Ymirlink data leak (2026.10.29)](https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/))

## 3. Prevention Checkpoints

- **Email-delivery processor:** Regularly check the library patch status of the email-delivery solution.
- **Staff sessions:** Prevent a single support staff session from being used to enter other systems.
- **Outsourced data:** Pass the delivery company only the items needed for delivery and leave out internal identifiers.

## References

- SmartScope, Summary of companies affected by the Ymirlink data leak (2026.10.29): https://smartscope.blog/blog/ymirlink-unauthorized-access-am-i-affected-details-approximately-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
