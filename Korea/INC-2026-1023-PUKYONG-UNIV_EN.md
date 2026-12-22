# [Incident Record] Pukyong National University (국립부경대학교) (tuition payment Campus e-Moa system)

> Summary: Names, student IDs, payment amounts, virtual accounts, etc. of 5,106 students and 2 staff. Attacker created an administrator account via a vulnerability in the outsourced payment system and looked up data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1023-PUKYONG-UNIV |
| Target | Pukyong National University (tuition payment Campus e-Moa system) |
| Category | Domestic |
| Occurred | 10.17 |
| Disclosed | 10.23 |
| Type | Unauthorized administrator account creation |
| Damage | Names, student IDs, payment amounts, virtual accounts, etc. of 5,106 students and 2 staff |
| Cause | Attacker created an administrator account via a vulnerability in the outsourced payment system and looked up data |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.17: From 12:57 on 10.17 to 9:27 on 10.18, an external attacker exploited a vulnerability in the Campus e-Moa tuition payment system (operated by Suhyup Bank (수협은행)) to create an administrator account without authorization and look up personal data. [Reported]
- 10.20: The university learned of the leak around 9:40 p.m. when the attacker demanded money using the stolen data. [Reported]
- 10.23: The university announced the leak of 5,108 people including 5,106 students and 2 staff, and said it reported to the Ministry of Education and PIPC and requested a police investigation. It explained that resident registration numbers etc. were not leaked. [Reported]

## 2. Attack Techniques

- An external attacker exploited a security vulnerability in the Campus e-Moa system operated by Suhyup Bank; the specific vulnerability was not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Personal data of 5,108 Pukyong National University students and staff leaked… incident recognized after attacker's money demand (2026.10.25)](https://www.dailysecu.com/news/articleView.html?idxno=209051))
- The attacker created an unauthorized administrator account and looked up personal data of students and staff. [Reported] ([Dailysecu, [Exclusive] Personal data of 5,108 Pukyong National University students and staff leaked… incident recognized after attacker's money demand (2026.10.25)](https://www.dailysecu.com/news/articleView.html?idxno=209051))
- The incident came to light when the attacker demanded money using the leaked data. [Reported] ([Dailysecu, [Exclusive] Personal data of 5,108 Pukyong National University students and staff leaked… incident recognized after attacker's money demand (2026.10.25)](https://www.dailysecu.com/news/articleView.html?idxno=209051))
- The university blocked new sign-ups, disabled the unauthorized account, and blocked attack IPs, and planned to strengthen sign-up/authentication security and limit bulk lookups. [Reported] ([Dailysecu, [Exclusive] Personal data of 5,108 Pukyong National University students and staff leaked… incident recognized after attacker's money demand (2026.10.25)](https://www.dailysecu.com/news/articleView.html?idxno=209051))

## 3. Prevention Checkpoints

- **Outsourced payment system:** Prevent administrator accounts from being created through ordinary paths such as the sign-up screen, and require separate approval and two-factor authentication for granting administrator rights. (based on inferred path)
- **Joint university-bank monitoring:** Set real-time alerts on new administrator account creation and bulk personal data lookups to catch them before the attacker's money demand.
- **Reducing damage:** Limit how many records a lookup screen can show at once, and since virtual accounts and payment amounts leaked, include a warning about payment demands impersonating the university or bank in the notice.

## References

- Dailysecu, [Exclusive] Personal data of 5,108 Pukyong National University students and staff leaked… incident recognized after attacker's money demand (2026.10.25): https://www.dailysecu.com/news/articleView.html?idxno=209051
- KNN, Pukyong National University tuition system hacked, personal data of 5,000-plus people leaked (2026.10.29): https://news.knn.co.kr/news/article/193774

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
