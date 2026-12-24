# [Incident Record] Busan Transportation Corporation (부산교통공사) (Busan metro mobile app)

> Summary: App users' name, birth date, contact, CI and password may have leaked; scale undisclosed. Outside access to website and app; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-HUMETRO |
| Target | Busan Transportation Corporation (부산교통공사) (Busan metro mobile app) |
| Category | Domestic |
| Occurred | 12.23 |
| Disclosed | 12.24 |
| Type | Unauthorized access |
| Damage | App users' name, birth date, contact, CI and password may have leaked; scale undisclosed |
| Cause | Outside access to website and app; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.23: The website and mobile app were accessed from outside. No damage to the website was found. [Reported]
- 12.24: The operator said the app showed signs of a leak. Affected users are not yet identified. [Reported]
- It checked systems, took emergency measures and isolated the network. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Newsis, Busan Transportation Corporation says app data may have leaked (2026.12.24)](https://www.newsis.com/view/NISX20261224_0003923785))
- Where we looked: Newsis, Dailysecu.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check authentication and permission checks on the app's APIs.
- **CI values:** Encrypt identity verification values separately and keep them out of app responses.

## References

- Newsis, Busan Transportation Corporation says app data may have leaked (2026.12.24): https://www.newsis.com/view/NISX20261224_0003923785
- Dailysecu, SNUH patient data leaked; Busan metro app also breached (2026.12.25): https://www.dailysecu.com/news/articleView.html?idxno=210490

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
