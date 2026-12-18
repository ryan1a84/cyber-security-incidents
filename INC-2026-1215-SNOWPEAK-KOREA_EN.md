# [Incident Record] Snow Peak Korea (스노우피크코리아) (Japanese Headquarters Membership System GMP)

> Summary: Possible leak of domestic members' tier, points and transaction information; scale undisclosed. 7,313 abnormal calls to the Japanese headquarters' member search API; vulnerability undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-SNOWPEAK-KOREA |
| Target | Snow Peak Korea (Japanese Headquarters Membership System GMP) |
| Category | Domestic |
| Occurred | 10.29 |
| Disclosed | 12.15 |
| Type | Abnormal API calls |
| Damage | Possible leak of domestic members' tier, points and transaction information; scale undisclosed |
| Cause | 7,313 abnormal calls to the Japanese headquarters' member search API; vulnerability undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.29: From this day until November 9, 7,313 abnormal member search API calls occurred in the global membership tier and points management system (GMP) operated by the Japanese headquarters, with signs that some member data was sent externally. [Reported]
- 11.13: The Japanese headquarters became aware of this, blocked the abnormal call path, strengthened access permissions and ran an emergency vulnerability check. [Reported]
- 12.15: It was reported that Snow Peak Korea said it had informed all Korean members included in the lookup scope of a possible leak and reported to the PIPC and others. The affected items include member ID number, tier, points, order number, order date and time, transaction amount and store code; it explained that names, contact details, passwords and card information are not in this system. It said the domestic online store and its own systems were not breached. [Reported]

## 2. Attack Techniques

- The attack consisted of 7,313 abnormal calls to the member search API of the Japanese headquarters' GMP; because search conditions were not logged, it was not possible to identify which members were looked up. The exploited vulnerability and permission verification method were not disclosed. [Reported] ([Dailysecu (데일리시큐), Snow Peak Japan headquarters system breached… possible leak of Korean member information confirmed (2026.12.15)](https://www.dailysecu.com/news/articleView.html?idxno=210255))

## 3. Prevention Checkpoints

- **Headquarters member search API:** Apply per-caller permission verification and lookup scope limits, and rate-limit bulk and repeated search calls. (based on inferred path)
- **Logs:** Record search conditions and returned record counts in API logs to catch abnormal lookups immediately and make it possible to identify affected members in an incident.
- **Overseas headquarters systems:** Minimize the domestic member data fields passed to headquarters systems, and set the timing of headquarters incident notification and the domestic reporting procedure in contracts and internal rules.

## References

- Dailysecu, Snow Peak Japan headquarters system breached… possible leak of Korean member information confirmed (2026.12.15): https://www.dailysecu.com/news/articleView.html?idxno=210255

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
