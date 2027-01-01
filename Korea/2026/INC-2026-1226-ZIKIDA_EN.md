# [Incident Record] ZIKIDA (지키다) (privacy compliance SaaS)

> Summary: Users' names, emails and mobile numbers; scale undisclosed. Unauthorized access to the cloud production system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1226-ZIKIDA |
| Target | ZIKIDA (지키다) (privacy compliance SaaS) |
| Category | Domestic |
| Occurred | 12.23 |
| Disclosed | 12.26 |
| Type | Unauthorized access |
| Damage | Users' names, emails and mobile numbers; scale undisclosed |
| Cause | Unauthorized access to the cloud production system; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- 12.23 about 02:15: Outsiders accessed the cloud production system. It was noticed about 16:00 the same day. [Official]
- The system was stopped and the access path blocked. The company said it had filed breach and leak reports. [Reported]
- The service helps clients supervise their data processors. It earned the CSAP SaaS standard-grade certification in March. [Reported]
- The notice carries no posting date. The disclosure date is the earliest day the notice was seen (12.26). [Inferred]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([ZIKIDA, leak notice (2026.12)](https://www.zikida.com/index2.html))
- Where we looked: ZIKIDA notice, NBN TV.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Limit admin access to the company network or VPN and review access logs around 12.23.
- **Client companies:** Ask whether contacts of data processors uploaded for reviews were included.

## References

- ZIKIDA, leak notice (2026.12, 12.26 checked): https://www.zikida.com/index2.html
- NBN TV, ZIKIDA breached (2026.12.27): https://www.nbntv.co.kr/news/articleView.html?idxno=4029748

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
