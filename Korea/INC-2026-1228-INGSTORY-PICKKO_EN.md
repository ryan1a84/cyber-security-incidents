# [Incident Record] INGStory (아이엔지스토리) (study cafe kiosk service Pickko)

> Summary: Member numbers and stores used; some names and last 8 phone digits; scale undisclosed. Abnormal external access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-INGSTORY-PICKKO |
| Target | INGStory (아이엔지스토리) (study cafe kiosk service Pickko) |
| Category | Domestic |
| Occurred | 12.26 |
| Disclosed | 12.28 |
| Type | Abnormal external access |
| Damage | Member numbers and stores used; some names and last 8 phone digits; scale undisclosed |
| Cause | Abnormal external access; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.26, 02:43–11:36: Abnormal access lasted about 8 hours 53 minutes. [Official]
- 12.28: The company posted its findings. Members it could not contact were told on the website. [Official]
- The same company runs the study cafe brand Jaksim. The notice does not mention it. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([Pickko, Findings on the December 26 security issue (2026.12.28)](https://www.pickko.co.kr/notice))
- Where we looked: Pickko notice, Naeoe Economic TV.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Alert at once when overnight member lookups exceed the usual level.
- **Store solutions:** Separate data access by store so one account cannot see all members.

## References

- Pickko, Findings on the December 26 security issue (2026.12.28): https://www.pickko.co.kr/notice
- Naeoe Economic TV, INGStory Pickko data leak (2026.12.30): https://www.nbntv.co.kr/news/articleView.html?idxno=4029979

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
