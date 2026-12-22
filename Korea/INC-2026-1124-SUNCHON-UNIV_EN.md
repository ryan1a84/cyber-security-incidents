# [Incident Record] Sunchon National University (국립순천대학교) (legacy Hyangnimtong system)

> Summary: Passwords of 6,772 accounts changed without authorization; leak scale undisclosed. Abuse of a vulnerable feature in the legacy Hyangnimtong system; technique undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-SUNCHON-UNIV |
| Target | Sunchon National University (legacy Hyangnimtong system) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.24 |
| Type | Web vulnerability |
| Damage | Passwords of 6,772 accounts changed without authorization; leak scale undisclosed |
| Cause | Abuse of a vulnerable feature in the legacy Hyangnimtong system; technique undisclosed |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.24: Sunchon National University's Information and Computing Center issued an apology, saying it had confirmed signs that some users' personal data was leaked through abnormal external access to the legacy Hyangnimtong system. [Reported]
- 11.24: It reported to the Personal Information Protection Commission and KISA and opened a lookup page to check leak status by name, student (employee) number and date of birth. [Reported]
- 11.25: According to Boannews, passwords of 6,772 accounts were changed without authorization and records of unauthorized personal data queries were also confirmed. The university said it became aware within 4 hours of the incident. [Reported]

## 2. Attack Techniques

- The university said it urgently patched the vulnerability and blocked the external access path, but did not disclose the vulnerability exploited. [Reported] ([Dailysecu, Sunchon National University hacked… signs of personal data leak from legacy Hyangnimtong system confirmed (2026.11.25)](https://www.dailysecu.com/news/articleView.html?idxno=209706))
- Passwords of a total of 6,772 accounts were changed without authorization; the university restored them and blocked access to the vulnerable feature. [Reported] ([Boannews, Possible personal data leak at Sunchon National University... signs of unauthorized personal data queries too (2026.11.25)](https://www.boannews.com/news/articleView.html?idxno=147538))

## 3. Prevention Checkpoints

- **Legacy portal/academic system:** Check that identity verification and session validation are performed server-side in password change/reset functions, and shut down unused legacy systems. (based on inferred path)
- **Detection:** Alert on patterns where passwords of many accounts change in a short time.
- **Damage reduction:** Terminate all sessions of the changed accounts and add multi-factor authentication to campus SSO.

## References

- Dailysecu, Sunchon National University hacked… signs of personal data leak from legacy Hyangnimtong system confirmed (2026.11.25): https://www.dailysecu.com/news/articleView.html?idxno=209706
- Boannews, Possible personal data leak at Sunchon National University... signs of unauthorized personal data queries too (2026.11.25): https://www.boannews.com/news/articleView.html?idxno=147538

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
