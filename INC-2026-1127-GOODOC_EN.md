# [Incident Record] Goodoc (굿닥)

> Summary: 93,332 people. Authentication vulnerability in booking management API.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-GOODOC |
| Target | Goodoc |
| Category | Domestic |
| Occurred | 11.27 |
| Disclosed | 11.27 |
| Type | API |
| Damage | 93,332 people |
| Cause | Authentication vulnerability in booking management API |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- In section 3.8 of the report, it is covered together under the 'Yellow Umbrella (노란우산) / Goodoc' entry.
- Goodoc: An API authentication vulnerability in the hospital booking management service was the cause; it held ISMS-P certification obtained in 2024 [Official/Reported].

## 2. Attack Techniques

- Unauthorized access to the booking management system occurred around 11:17 on November 27. [Reported] ([Daily Pharm (데일리팜), Telemedicine app patient personal data leaked… hospital registration history included (2026.12.3)](https://m.dailypharm.com/user/news/345316))
- Right after detection, the access path was blocked and a web application firewall (WAF) newly configured. [Official] ([Daily Pharm, Telemedicine app patient personal data leaked… hospital registration history included (2026.12.3)](https://m.dailypharm.com/user/news/345316))
- The leak was reported to PIPC at 11:20 on November 30. [Reported] ([Daily Pharm, Telemedicine app patient personal data leaked… hospital registration history included (2026.12.3)](https://m.dailypharm.com/user/news/345316))
- Goodoc was also fined in 2023 for inadequate safety measures. [Reported] ([Daily Pharm, Pharmacists' group criticizes Goodoc leak of 90,000 people's data (2026.12.4)](https://dailypharm.com/user/news/345381))

## 3. Prevention Checkpoints

- **Booking management API:** Verify hospital account authentication and lookup authorization on the server for every call.
- **Booking lookup volume:** Detect and cut off bulk booking data lookups by a single account.

## References

- iNews24 (아이뉴스24), Goodoc (2026.12.3): https://inews24.com/view/2033402
- Daily Pharm, Telemedicine app patient personal data leaked… hospital registration history included (2026.12.3): https://m.dailypharm.com/user/news/345316
- Daily Pharm, Pharmacists' group criticizes Goodoc leak of 90,000 people's data (2026.12.4): https://dailypharm.com/user/news/345381

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
