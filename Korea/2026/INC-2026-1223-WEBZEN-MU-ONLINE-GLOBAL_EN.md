# [Incident Record] Webzen (웹젠) (global MU Online and SUN Classic)

> Summary: Some players' account IDs and email addresses; scale undisclosed. Unauthorized access to a friend-invite event web server; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-WEBZEN-MU-ONLINE-GLOBAL |
| Target | Webzen (웹젠) (global MU Online and SUN Classic) |
| Category | Domestic Game |
| Occurred | early 12 |
| Disclosed | 12.23 |
| Type | Unauthorized access |
| Damage | Some players' account IDs and email addresses; scale undisclosed |
| Cause | Unauthorized access to a friend-invite event web server; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- Early December: There was unauthorized external access. [Official]
- 12.23: The company disclosed signs of intrusion and advised password changes. [Reported]
- 12.25: It confirmed that account IDs and emails leaked. It found no evidence that passwords, tokens or payment data were exposed. [Official]
- Whether this is the same attack as MU Monarch (INC-2026-1218-WEBZEN-MU-MONARCH) is unconfirmed. [Reported]
- 12.28: The company said the breached system was a web server for a friend-invite event, separate from the game servers. [Reported]
- SUN Classic global was named in the same notice. On 12.30 Webzen said no leak was confirmed there. On 12.31 DailySecu reported that the leak was confirmed on 12.25 and that the 12.28 notice disclosed leaked IDs and emails of some SUN Classic players. The two accounts differ. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([Webzen, Important Notice of a Personal Data Breach (2026.12.25)](https://muonline.webzen.com/en/news/notices/all/35888/important-notice-of-a-personal-data-breach))
- Where we looked: Webzen notice, Daily Secu, MMOHuts.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check whether other games' operation servers use the IP check that failed in MU Monarch.
- **Game accounts:** Expect credential stuffing with leaked emails; turn on login rate limits and new-device checks.

## References

- Webzen, Important Notice of a Personal Data Breach (2026.12.25): https://muonline.webzen.com/en/news/notices/all/35888/important-notice-of-a-personal-data-breach
- Daily Secu, Webzen global MU Online also hacked (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210538
- The Elec, Webzen event web server breached (2026.12.28): https://www.thelec.kr/news/articleView.html?idxno=67430
- Metro Seoul, Year-end hacks at Neowiz, Webzen and Smilegate (2026.12.30): https://www.metroseoul.co.kr/article/20261230500727
- Daily Secu, Webzen SUN Classic hacked (2026.12.31): https://www.dailysecu.com/news/articleView.html?idxno=210623

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
