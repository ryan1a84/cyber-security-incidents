# [Incident Record] Dukkeobi Sesang (real estate direct-deal platform Peterpan's Good Room Search)

> Summary: Some members' names, contact numbers, emails, IDs and some purchase information. Unauthorized access by an external third party, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1115-PETERPAN |
| Target | Dukkeobi Sesang (두꺼비세상) (real estate direct-deal platform Peterpan's Good Room Search (피터팬의 좋은방 구하기)) |
| Category | Domestic |
| Occurred | 11.11 |
| Disclosed | 11.15 |
| Type | Unauthorized access |
| Damage | Some members' names, contact numbers, emails, IDs and some purchase information |
| Cause | Unauthorized access by an external third party, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.11: Around 2 a.m., an unauthorized external third party accessed the system and queried and exfiltrated some purchase information and personal data. [Official]
- 11.12: Around 18:00, the company identified the leak and took emergency security measures. [Official]
- 11.15: A customer notice disclosed the leak of some members' names, mobile numbers, emails and IDs, 9 days after the same operator's Apartner (아파트너) leak notice (11.6). [Reported]

## 2. Attack Techniques

- An unauthorized external third party gained unauthorized access to the system; the specific method was not disclosed. [Official] ([SBS Biz, Real estate direct-deal platform 'Peterpan' also breached… customer personal data leaked (2026.11.15)](https://biz.sbs.co.kr/amp/article/20000346489))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: SBS Biz

## 3. Prevention Checkpoints

- **Cause undisclosed:** This is the same operator's second incident in 3 weeks, so review access controls on accounts, infrastructure and admin functions shared by both services together.
- **Catch it earlier:** Set detection alerts for bulk queries and exfiltration in the early-morning hours.

## References

- SBS Biz, Real estate direct-deal platform 'Peterpan' also breached… customer personal data leaked (2026.11.15): https://biz.sbs.co.kr/amp/article/20000346489

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
