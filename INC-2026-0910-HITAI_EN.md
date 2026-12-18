# [Incident Record] Apptube (Hitai app)

> Summary: Nicknames, mobile numbers, reservation and payment-linked history of 163,743 people. Unauthorized queries via an API vulnerability left in place to support old app versions.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0910-HITAI |
| Target | Apptube (앱튜브) (Hitai (하이타이) app) |
| Category | Domestic |
| Occurred | 9.3 |
| Disclosed | 9.10 |
| Type | Unauthorized API queries |
| Damage | Nicknames, mobile numbers, reservation and payment-linked history of 163,743 people |
| Cause | Unauthorized queries via an API vulnerability left in place to support old app versions |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 9.3: Around 2 p.m., an attacker exploited a vulnerability in an API supporting older app versions to query personal data without authorization. [Reported]
- 9.7: The company recognized the incident, blocked access and reported to KISA. [Reported]
- 9.10: The initial leak notice was posted. [Reported]
- 10.23: A follow-up notice disclosed that 163,743 people, counted by unique mobile number, had their nicknames, phone numbers, reservation history, order times, transaction IDs and cancellation keys leaked, and offered compensation of four 5,000 KRW coupons. It explained that card numbers were masked. [Reported]

## 2. Attack Techniques

- The attacker exploited a security vulnerability in an API kept to support users of older app versions to query personal data without authorization. [Reported] ([Dailysecu (데일리시큐), Hitai hack leaks personal data of 163,743 people (2026.11.2)](https://www.dailysecu.com/news/articleView.html?idxno=209241))

## 3. Prevention Checkpoints

- **API:** Retire APIs for old apps or apply the same authentication and object-level authorization checks as the current API.
- **Detection:** Monitor anomalies in call volume and number of queried targets per API to catch bulk viewing early.
- **Data:** Minimize response fields so unnecessary values such as transaction IDs and cancellation keys are not returned.

## References

- Dailysecu, Hitai hack leaks personal data of 163,743 people, affected customers compensated with 20,000 KRW discount coupons (2026.11.2): https://www.dailysecu.com/news/articleView.html?idxno=209241

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
