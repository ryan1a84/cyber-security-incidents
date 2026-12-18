# [Incident Record] eTomato (News Tomato / Tomato TV login)

> Summary: Member names, mobile numbers, emails and some addresses, scale undisclosed. Exploitation of a vulnerability in an affiliate website's login page.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0917-ETOMATO |
| Target | eTomato (이토마토) (News Tomato (뉴스토마토) / Tomato TV (토마토TV) login) |
| Category | Domestic |
| Occurred | 7.13 |
| Disclosed | 9.17 |
| Type | Web vulnerability |
| Damage | Member names, mobile numbers, emails and some addresses, scale undisclosed |
| Cause | Exploitation of a vulnerability in an affiliate website's login page |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 9.17: eTomato notified members by text that an external intrusion into the login system on the morning of 9.15 had altered member data, and that IDs (mobile numbers), nicknames, encrypted passwords and emails may have been accessed. [Official]
- 11.3: The company confirmed that an external hacker accessed the personal data DB through a website vulnerability. The attacks took place on 7.13–20 and 9.6. [Official]
- 11.6: The company notified members of the leak and apologized, and completed a breach report to KISA and a suspected-leak report to the PIPC. [Official]

## 2. Attack Techniques

- The attacker queried eTomato member data through a vulnerability in the login pages of affiliates News Tomato and Tomato TV, not eTomato itself. [Official] ([Dailysecu (데일리시큐), [Exclusive] eTomato hack leaks member personal data, exploiting News Tomato/Tomato TV login vulnerability (2026.11.6)](https://www.dailysecu.com/news/articleView.html?idxno=209348))
- The vulnerability type (whether SQL injection, etc.) was not disclosed, and it took about 113 days from the first attack to confirmation. [Reported] ([Dailysecu, [Exclusive] eTomato hack leaks member personal data, exploiting News Tomato/Tomato TV login vulnerability (2026.11.6)](https://www.dailysecu.com/news/articleView.html?idxno=209348))
- In the September intrusion, login information was altered and recovery work was done. [Official] ([Boannews (보안뉴스), eTomato member data altered by external system intrusion (2026.9.17)](https://www.boannews.com/news/articleView.html?idxno=145935))

## 3. Prevention Checkpoints

- **Affiliate login pages:** Penetration-test affiliate login functions that query the integrated member DB and strengthen input validation.
- **Catch it earlier:** Detect bulk/abnormal queries through login pages to cut the 113-day time to detection.
- **Reduce damage:** Limit affiliate sites' access to the shared member DB to only the columns they need.

## References

- Dailysecu, [Exclusive] eTomato hack leaks member personal data, exploiting News Tomato/Tomato TV login vulnerability (2026.11.6): https://www.dailysecu.com/news/articleView.html?idxno=209348
- Boannews, eTomato member data altered by external system intrusion (2026.9.17): https://www.boannews.com/news/articleView.html?idxno=145935

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
