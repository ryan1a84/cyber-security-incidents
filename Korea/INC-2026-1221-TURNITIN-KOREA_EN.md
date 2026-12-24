# [Incident Record] Turnitin (턴잇인) (plagiarism checker; Korea University and other Korean universities)

> Summary: Name and email of 981 Korea University students, some document titles; other universities being checked. Hack of the US headquarters service.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-TURNITIN-KOREA |
| Target | Turnitin (턴잇인) (plagiarism checker; Korea University and other Korean universities) |
| Category | Domestic |
| Occurred | 10.01–11.23 |
| Disclosed | 12.21 |
| Type | Breach at overseas HQ service |
| Damage | Name and email of 981 Korea University students, some document titles; other universities being checked |
| Cause | Hack of the US headquarters service |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 10.1–11.23: Unauthorized access to the US service is listed for this period. [Reported]
- 12.21: A leak of 981 Korea University students was reported. Seoul National and Yonsei asked the Korean office; their scale is not confirmed. [Reported]
- Turnitin Korea said original paper files did not leak. [Reported]

## 2. Attack Techniques

- The overseas HQ of a service used by universities was breached and Korean student data leaked. The Korean office said it had not been given details. [Reported] ([Edaily report (2026.12.21)](https://www.edaily.co.kr/News/Read?newsId=02361606645680816&mediaCodeNo=257))
- Where we looked: Edaily report, Today Leaked.

## 3. Prevention Checkpoints

- **Universities:** Send external services only minimal identifiers and limit names and emails.
- **Notice deadline:** Universities must report and notify even for overseas breaches, so put a notice deadline in contracts.

## References

- Edaily report (2026.12.21): https://www.edaily.co.kr/News/Read?newsId=02361606645680816&mediaCodeNo=257
- Today Leaked, Turnitin entry (2026.12.21, private tracker): https://today-leaked.web.app/breach/turnitin-korea-2026-12/

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
