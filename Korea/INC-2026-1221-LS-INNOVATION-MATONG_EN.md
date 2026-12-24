# [Incident Record] LS Innovation (엘에스이노베이션) (massage booking app Matong)

> Summary: Possible leak of ID, nickname, mobile and encrypted password; scale undisclosed. Unauthorized outside access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-LS-INNOVATION-MATONG |
| Target | LS Innovation (엘에스이노베이션) (massage booking app Matong) |
| Category | Domestic |
| Occurred | 12.06 (noticed) |
| Disclosed | 12.21 |
| Type | Unauthorized access |
| Damage | Possible leak of ID, nickname, mobile and encrypted password; scale undisclosed |
| Cause | Unauthorized outside access; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.6: The breach was noticed about 11:30 p.m. A security update came out on 12.9. [Reported]
- 12.21: The apology was reported. It carries no date. Users said they received voice phishing calls. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([The Public report (2026.12.21)](https://www.thepublic.kr/news/articleView.html?idxno=332407))
- Where we looked: The Public report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start with access logs of member lookup APIs and admin pages.
- **User notice:** Use of sensitive services can be used for extortion, so notify within 72 hours of discovery.

## References

- The Public report (2026.12.21): https://www.thepublic.kr/news/articleView.html?idxno=332407

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
