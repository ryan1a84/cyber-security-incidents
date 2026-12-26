# [Incident Record] Hazel Health (school telehealth, USA)

> Summary: Data of 115,000 Chicago and 42,500 Virginia students exposed. Unauthorized access at school vendor, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-HAZEL-HEALTH |
| Target | Hazel Health (school telehealth, USA) |
| Category | Overseas |
| Occurred | 9.4~9.9 |
| Disclosed | 12.11 |
| Type | Data leak |
| Damage | Data of 115,000 Chicago and 42,500 Virginia students exposed |
| Cause | Unauthorized access at school vendor, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Hazel Health, which provides telehealth to more than 200 school districts, was breached from September 4 to 9. It came to light when Henrico County schools in Virginia told families on December 11. [Reported]
- Names, birth dates and student IDs of about 42,500 current and former Henrico students were exposed. Chicago Public Schools announced 115,000 affected on December 22, and a Colorado district also reported it. [Reported]
- In Chicago, health information may be involved for about 1% of students referred for extra services. Chicago's contract with Hazel had already ended in June. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Chalkbeat Chicago, Chicago Public Schools' former virtual therapy provider reports student data breach (2026.12)](https://www.chalkbeat.org/chicago/2026/12/23/hazel-health-data-breach-reveals-student-information/))
- Where we looked: Chalkbeat Chicago, WWBT(12 On Your Side).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Districts should require the vendor to state the entry path and accessed fields in writing.
- **Delete after contract end:** Have vendors delete student data within 30 days of contract end and provide proof.

## References

- Chalkbeat Chicago, Chicago Public Schools' former virtual therapy provider reports student data breach (2026.12.23): https://www.chalkbeat.org/chicago/2026/12/23/hazel-health-data-breach-reveals-student-information/
- WWBT(12 On Your Side), Data breach compromises information of about 42,500 current, former Henrico students (2026.12.14): https://www.12onyourside.com/2026/12/14/more-than-4200-current-former-henrico-students-impacted-by-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
