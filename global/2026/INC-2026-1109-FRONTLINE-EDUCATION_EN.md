# [Incident Record] Frontline Education (School Administration Software, USA)

> Summary: Over 3.08 million people; Social Security numbers, ID documents and health insurance information. Exploitation of a third-party software vulnerability; product name undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-FRONTLINE-EDUCATION |
| Target | Frontline Education (School Administration Software, USA) |
| Category | Overseas |
| Occurred | 2026.8 (detected 8.14) |
| Disclosed | 11.9 |
| Type | Data leak |
| Damage | Over 3.08 million people; Social Security numbers, ID documents and health insurance information |
| Cause | Exploitation of a third-party software vulnerability; product name undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US K-12 school administration software company Frontline Education reported 3,085,266 affected people to the Indiana Attorney General [Official].
- Earlier filings in other states totaled about 1.3 million people, and the victims are school staff and students [Reported].

## 2. Attack Techniques

- The attacker got into part of the environment by exploiting a vulnerability in a third-party software product. The product name was not disclosed. [Official] ([SecurityWeek, Over 3 Million People Hit by Frontline Education Data Breach (2026.11)](https://www.securityweek.com/3-million-people-hit-by-frontline-education-data-breach/))
- It was detected on August 14 and blocked the next day. [Official] ([SecurityWeek, Over 3 Million People Hit by Frontline Education Data Breach (2026.11)](https://www.securityweek.com/3-million-people-hit-by-frontline-education-data-breach/))
- Leaked items are Social Security numbers, dates of birth, driver's license and passport numbers, health insurance information such as Medicaid IDs, and student IDs. [Official] ([SecurityWeek, Over 3 Million People Hit by Frontline Education Data Breach (2026.11)](https://www.securityweek.com/3-million-people-hit-by-frontline-education-data-breach/))
- No group has claimed the attack. [Reported] ([SecurityWeek, Over 3 Million People Hit by Frontline Education Data Breach (2026.11)](https://www.securityweek.com/3-million-people-hit-by-frontline-education-data-breach/))

## 3. Prevention Checkpoints

- **Externally exposed products:** Apply emergency patches for internet-facing third-party products immediately based on the asset inventory (based on inferred path).
- **Student data:** Encrypt Social Security and ID numbers separately and reduce lookup permissions.
- **Customer notification:** Since the company holds data for many schools, keep logs that allow per-school impact scope to be extracted immediately.

## References

- SecurityWeek, Over 3 Million People Hit by Frontline Education Data Breach (2026.11.9): https://www.securityweek.com/3-million-people-hit-by-frontline-education-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
