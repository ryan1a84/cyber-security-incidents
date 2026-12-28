# [Incident Record] Sky Labs (스카이랩스) (CART BP ring blood pressure monitor)

> Summary: 343 patient reports, without names. Abnormal external access; flaw type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1227-SKYLABS |
| Target | Sky Labs (스카이랩스) (CART BP ring blood pressure monitor) |
| Category | Domestic |
| Occurred | 12.23 (confirmed) |
| Disclosed | 12.27 |
| Type | Unauthorized access |
| Damage | 343 patient reports, without names |
| Cause | Abnormal external access; flaw type undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.23: Routine monitoring found abnormal external access. [Reported]
- 12.27: An apology was posted. It said the reports alone cannot identify a person or hospital. [Reported]
- The health data fields and number of patients were not disclosed. [Reported]

## 2. Attack Techniques

- The company applied an emergency patch for the related flaw. The method and flaw type are undisclosed. [Reported] ([Daily Secu, Sky Labs hacked, 343 patient reports leaked (2026.12.27)](https://www.dailysecu.com/news/articleView.html?idxno=210525))
- Where we looked: Daily Secu (citing the company apology).

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check whether report files can be opened by guessing URLs or without login.

## References

- Daily Secu, Sky Labs hacked, 343 patient reports leaked (2026.12.27): https://www.dailysecu.com/news/articleView.html?idxno=210525

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
