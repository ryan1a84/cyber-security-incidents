# [Incident Record] Toomics (투믹스) (webtoon service)

> Summary: About 6 hours of service outage, impact on personal data undisclosed. Undisclosed (the company said only that it was an external attack).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-TOOMICS-OUTAGE |
| Target | Toomics (webtoon service) |
| Category | Domestic |
| Occurred | 12.3 |
| Disclosed | 12.4 |
| Type | External attack (type undisclosed) |
| Damage | About 6 hours of service outage, impact on personal data undisclosed |
| Cause | Undisclosed (the company said only that it was an external attack) |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Availability (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.3: Around 9 a.m. the company detected service errors caused by an external attack and began emergency maintenance; service was restored around 3 p.m. [Official]
- 12.4: The website announced what happened and a compensation plan including 10 coins for all members. The company explained the notice was late because it was working out details after recovery. [Official]
- 12.8: It was reported that the attack method, scope of damage and whether personal data was compromised had not been disclosed, and that no link to the March source code exposure incident had been confirmed. [Reported]

## 2. Attack Techniques

- The company described the cause only as "service errors due to an external attack." [Official] ([Toomics, [Notice] Emergency maintenance on 26.12.03 (Thu) completed and compensation (2026.12.4)](https://m.toomics.com/help/notice_list/no/135389))
- The specific attack method, scope of damage and whether personal data was compromised were not disclosed. [Reported] ([Digital Daily (디지털데일리), [Exclusive] "Signs of hacking again within a year?"… Toomics outage from external attack (2026.12.8)](https://www.ddaily.co.kr/page/view/2026120812174893008))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Toomics customer center notice (checked); Digital Daily 12.8 report (checked)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Since the attack type was not disclosed, review logs from the time of the outage for both a traffic flood (DDoS) and a server compromise, and tell users the result.
- **Cause undisclosed:** Also check whether any keys or accounts not changed since the March source code exposure remain.

## References

- Toomics, [Notice] Emergency maintenance on 26.12.03 (Thu) completed and compensation (2026.12.4): https://m.toomics.com/help/notice_list/no/135389
- Digital Daily, [Exclusive] "Signs of hacking again within a year?"… Toomics outage from external attack (2026.12.8): https://www.ddaily.co.kr/page/view/2026120812174893008

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
