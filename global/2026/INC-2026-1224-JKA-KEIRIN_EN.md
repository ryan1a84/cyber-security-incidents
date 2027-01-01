# [Incident Record] JKA (core keirin system and KEIRIN.JP, Japan)

> Summary: Races at all 8 venues postponed on 12.24, member data may have leaked. Unauthorized access to some servers of the 2022VIS system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-JKA-KEIRIN |
| Target | JKA (core keirin system and KEIRIN.JP, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.24 |
| Type | Service outage |
| Damage | Races at all 8 venues postponed on 12.24, member data may have leaked |
| Cause | Unauthorized access to some servers of the 2022VIS system, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- JKA, which runs keirin, announced on December 24 that some servers of its core vehicle information system had been accessed without authorization. [Reported]
- Races at eight venues on December 24 were moved to December 25, and some of those were then cancelled or postponed again. [Reported]
- Data of CTC official betting members may have leaked, and settlement and deposit processing for Mizuho Bank customers was delayed. [Reported]

## 2. Attack Techniques

- The accessed servers are part of 2022VIS, used to run races, and JKA is investigating with the system builder. [Reported] ([ITmedia, Unauthorized access to core keirin system, all races on the 24th halted (2026.12)](https://www.itmedia.co.jp/news/article/2612/24/2000004368/))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([ITmedia, Unauthorized access to core keirin system, all races on the 24th halted (2026.12)](https://www.itmedia.co.jp/news/article/2612/24/2000004368/))
- Where we looked: ITmedia, Security NEXT.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Once findings are out, check where the race operation network connects to the betting member network.
- **Continuity:** Prepare manual or standby procedures so races can go on when the core system stops.

## References

- ITmedia, Unauthorized access to core keirin system, all races on the 24th halted (2026.12.24): https://www.itmedia.co.jp/news/article/2612/24/2000004368/
- Security NEXT, Core keirin system breached, races and payments affected (2026.12.25): https://www.security-next.com/194711

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
