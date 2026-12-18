# [Incident Record] Stair Crusher Club (계단뿌셔클럽) (accessibility information app for people with limited mobility)

> Summary: Personal data of some members; fields and scale undisclosed. Unauthorized access by an outsider to the app service DB; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-STAIRCRUSHER-CLUB |
| Target | Stair Crusher Club (accessibility information app for people with limited mobility) |
| Category | Domestic |
| Occurred | 11.24 |
| Disclosed | 12.4 |
| Type | Unauthorized app DB access |
| Damage | Personal data of some members; fields and scale undisclosed |
| Cause | Unauthorized access by an outsider to the app service DB; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.24: An outsider accessed the app service database without authorization through the 28th. [Reported]
- 12.4: The service posted a 'Notice of personal data leak and possible leak' on its website, announcing that some members' data had been leaked and that the remaining members' data may have been leaked. [Official]
- 12.9: The number of records leaked, the fields and whether it was reported could not be confirmed from the article. [Reported]

## 2. Attack Techniques

- Only the fact that an outsider accessed the app service database without authorization was disclosed; the intrusion path and exploited vulnerability were not. [Reported] ([Dailysecu (데일리시큐), Accessibility information platform for people with limited mobility 'Stair Crusher Club' hacked… member personal data leaked (2026.12.9)](https://www.dailysecu.com/news/articleView.html?idxno=210114))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu 12.9 article

## 3. Prevention Checkpoints

- **Cause undisclosed:** First confirm that the app backend's DB connection details and cloud keys are not exposed in the app or public repositories, and that the DB is not open to the internet.
- **Cause undisclosed:** Keep DB access logs so you can determine which member data was queried.

## References

- Dailysecu, Accessibility information platform for people with limited mobility 'Stair Crusher Club' hacked… member personal data leaked (2026.12.9): https://www.dailysecu.com/news/articleView.html?idxno=210114

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
