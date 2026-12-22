# [Incident Record] NHN Waplat (NHN와플랫)

> Summary: Undisclosed, 10 items. Unauthenticated calls to admin APIs.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-NHN-WAPLAT |
| Target | NHN Waplat |
| Category | Domestic |
| Occurred | 11.24 |
| Disclosed | 11.27 |
| Type | Insufficient API access control |
| Damage | Undisclosed, 10 items |
| Cause | Unauthenticated calls to admin APIs |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Insufficient access control on some admin-system APIs exploited [Reported]
- Attacked for about 6 hours from 20:57 on November 24; the company learned of it through a call from its security operations center about 4 hours 30 minutes after it began [Reported].
- Admin APIs callable without authentication appear to have remained [Inferred].

## 2. Attack Techniques

- The attack began around 20:57 on November 24 and ended around 03:08 on the 25th. [Official] ([Dailysecu (데일리시큐), NHN Waplat hack (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210166))
- It was noticed around 01:27 on November 25 through a call from the security operations center. [Official] ([Dailysecu, NHN Waplat hack (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210166))
- Admin and user data were both collected through the admin APIs. [Official] ([Dailysecu, NHN Waplat hack (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210166))
- Even hashed passwords, external service IDs and phone model names were taken. [Official] ([Dailysecu, NHN Waplat hack (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210166))
- The company said it afterwards checked and blocked APIs callable without authentication. [Official] ([Dailysecu, NHN Waplat hack (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210166))
- A technical link with the NHN Cloud Gwangju region compromise (11.29) has not been confirmed. [Reported] ([Dailysecu, NHN Waplat hack (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210166))

## 3. Prevention Checkpoints

- **Admin APIs:** Find and block every admin API callable without authentication.
- **Admin API calls:** Alert immediately on bulk member lookups via admin APIs outside business hours.
- **Admin API responses:** Remove hashed passwords from admin API responses.

## References

- Dailysecu, NHN Waplat hack (2026.12.11): https://www.dailysecu.com/news/articleView.html?idxno=210166

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
