# [Incident Record] Wink Company (윙크컴퍼니) (lens app Wink and Hapa Kristin website)

> Summary: Reviews, reservation data and lens prescriptions; scale undisclosed. An automated program repeatedly called a review lookup feature that required no login.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1121-WINK-COMPANY |
| Target | Wink Company (lens app Wink and Hapa Kristin website) |
| Category | Domestic |
| Occurred | 6.20 |
| Disclosed | 11.21 |
| Type | Unauthorized API queries |
| Damage | Reviews, reservation data and lens prescriptions; scale undisclosed |
| Cause | An automated program repeatedly called a review lookup feature that required no login |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 6.20: From this day through November 18, customer reviews and reservation data were passed outside from the Wink app and the official Hapa Kristin (하파크리스틴) website. [Reported]
- 11.21: Wink Company told customers by text that internal member management numbers, partially masked nicknames and written reviews, reservation numbers, reservation dates and times, product names, quantities and lens prescriptions, and some customers' eye-related preference data had leaked. It said names, mobile numbers, login IDs and passwords did not leak. [Reported]
- 11.21: The company said it reported to KISA and blocked the abnormal access path. The number of affected customers and who collected the data were not disclosed, and there was no separate notice on the Hapa Kristin website. [Reported]

## 2. Attack Techniques

- The company explained that the data was passed outside as an external automated program repeatedly called the review lookup feature without login. [Reported] ([Digital Daily (디지털데일리), [Exclusive] "Vision data leaked too"… Wink and Hapa Kristin customer data stolen (2026.11.21)](https://www.ddaily.co.kr/page/view/2026112113453174397))
- The leak period was given as June 20 to November 18, meaning unauthenticated queries continued for about 5 months. [Reported] ([Digital Daily, [Exclusive] "Vision data leaked too"… Wink and Hapa Kristin customer data stolen (2026.11.21)](https://www.ddaily.co.kr/page/view/2026112113453174397))

## 3. Prevention Checkpoints

- **Review and reservation lookup API:** Remove fields such as member management numbers, reservation data and prescriptions from unauthenticated responses, and return only the minimum fields needed to show reviews.
- **Detection:** Apply rate limits and anomaly alerts to repeated sequential-ID calls from the same IP or client, so that collection lasting months is caught early.
- **Damage reduction:** Confirm the number of affected customers and notify them individually, and replace internal numbers that become identifying when combined with non-identifying tokens in external responses.

## References

- Digital Daily, [Exclusive] "Vision data leaked too"… Wink and Hapa Kristin customer data stolen (2026.11.21): https://www.ddaily.co.kr/page/view/2026112113453174397

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
