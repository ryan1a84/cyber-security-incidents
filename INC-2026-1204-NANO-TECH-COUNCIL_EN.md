# [Incident Record] Korea Nanotechnology Research Society (나노기술연구협의회) (Website)

> Summary: 19 items including members' education and career history; number of affected members undisclosed. Administrator account taken over through a file download function vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-NANO-TECH-COUNCIL |
| Target | Korea Nanotechnology Research Society (Website) |
| Category | Domestic |
| Occurred | 12.2 |
| Disclosed | 12.4 |
| Type | Web vulnerability / administrator account takeover |
| Damage | 19 items including members' education and career history; number of affected members undisclosed |
| Cause | Administrator account taken over through a file download function vulnerability |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.2: An external intrusion lasted about 2 hours 41 minutes, from 8:52 p.m. to 11:33 p.m. [Reported]
- 12.3: The breach was detected around 8 a.m. [Reported]
- 12.4: The society announced it had blocked the intrusion path, fixed the vulnerability, reset all member passwords and reported to the PIPC and KISA; the leak of 19 items including ID, contact details, address, affiliation, degree, major and administrator memos was reported. [Reported]

## 2. Attack Techniques

- An external intruder exploited a security vulnerability in the website's file download function to take over an administrator account and access member data. [Official] ([Dailysecu (데일리시큐), Korea Nanotechnology Research Society hacked, administrator account taken over and member data leaked (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209947))
- The intrusion lasted about 2 hours 41 minutes and was detected the next morning. [Reported] ([Dailysecu, Korea Nanotechnology Research Society hacked, administrator account taken over and member data leaked (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209947))

## 3. Prevention Checkpoints

- **Website file download:** Have the server accept the download path parameter only as a fixed list or ID to prevent arbitrary file access (path manipulation), and make sure configuration and account files cannot be read from web paths.
- **Administrator accounts:** Put access IP restrictions and two-factor authentication on the admin page, and catch night-time admin logins and bulk member lookups with alerts.
- **Reducing damage:** Cut unnecessary member items such as administrator memos, and keep warning researchers about impersonation emails.

## References

- Dailysecu, Korea Nanotechnology Research Society hacked, administrator account taken over and member data leaked (2026.12.4): https://www.dailysecu.com/news/articleView.html?idxno=209947

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
