# [Incident Record] Stay Management (스테이매니지먼트) (lodging reservation management)

> Summary: Guests' names, phones, lodging, dates and amounts possibly leaked; scale undisclosed. Unauthorized access to the internal management system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-STAY-MANAGEMENT |
| Target | Stay Management (스테이매니지먼트) (lodging reservation management) |
| Category | Domestic |
| Occurred | 12.13 |
| Disclosed | 12.18 |
| Type | Unauthorized access |
| Damage | Guests' names, phones, lodging, dates and amounts possibly leaked; scale undisclosed |
| Cause | Unauthorized access to the internal management system; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.13 about 11:42: Outsiders entered the internal management system. A notice was posted on 12.18. [Reported]
- The firm works with Naver, Yanolja and Yeogi Eottae. No breach of those platforms is confirmed. [Reported]
- Whether data was viewed or taken is being checked. KISA was told. [Reported]

## 2. Attack Techniques

- After entry, attackers tried to use AI services without permission and also reached the reservation system. [Reported] ([Daily Secu, lodging manager Stay Management hacked (2026.12.27)](https://www.dailysecu.com/news/articleView.html?idxno=210528))
- The initial method and flaw type are undisclosed. [Reported] ([Daily Secu, lodging manager Stay Management hacked (2026.12.27)](https://www.dailysecu.com/news/articleView.html?idxno=210528))
- Where we looked: Daily Secu (citing the company notice).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Find AI service keys left in code or server settings, revoke them and set usage limits.
- **Reservation data:** Delete guests' contacts after the stay is settled.

## References

- Daily Secu, lodging manager Stay Management hacked (2026.12.27): https://www.dailysecu.com/news/articleView.html?idxno=210528

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
