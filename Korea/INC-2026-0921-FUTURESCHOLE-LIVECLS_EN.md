# [Incident Record] Futureschole (퓨쳐스콜레) (LiveClass)

> Summary: Students' names, emails, mobile phones, etc.; scale undisclosed. Unauthorized access to the student information lookup function; the account used for lookups was suspended.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0921-FUTURESCHOLE-LIVECLS |
| Target | Futureschole (퓨쳐스콜레) (LiveClass) |
| Category | Domestic |
| Occurred | 9.11 |
| Disclosed | 9.21 |
| Type | Abuse of lookup function |
| Damage | Students' names, emails, mobile phones, etc.; scale undisclosed |
| Cause | Unauthorized access to the student information lookup function; the account used for lookups was suspended |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 9.11: On two days, the 11th and 14th, customer personal data leaked through unauthorized access via the student information lookup function. [Reported]
- 9.15: The company confirmed the leak during an internal security review and suspended the account involved. [Reported]
- 9.21: Customer companies and instructors running courses on LiveClass, such as SecureMentor (시큐어멘토), also notified members of the leak. [Reported]
- 12.23: It was breached again through an internal function bypass. See the separate record INC-2026-1225-FUTURESCHOLE-LIVECLS-2. [Reported]

## 2. Attack Techniques

- Unauthorized access occurred through the student information lookup function via an external attack; the company said it suspended the account used for the lookups and tightened access rights to the lookup function. [Reported] ([ZDNet Korea (지디넷코리아), Online course platform 'LiveClass' hacked...personal data leaked (2026.9.21)](https://zdnet.co.kr/view/?no=20260921163428))

## 3. Prevention Checkpoints

- **LiveClass lookup function:** Verify the ownership relationship between the requesting account and the course in the student lookup API, and set per-account lookup limits. (based on inferred path)
- **Operations monitoring:** Raise an immediate alert when one account bulk-queries student information across multiple courses in a short time.
- **Customer response:** Keep lookup logs so that lists of affected people can be quickly split and notified per customer company that runs courses.

## References

- ZDNet Korea, Online course platform 'LiveClass' hacked...personal data leaked (2026.9.21): https://zdnet.co.kr/view/?no=20260921163428

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
