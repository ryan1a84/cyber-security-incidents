# [Incident Record] Victorian Department of Education (Australia)

> Summary: Public school students' names, school emails and encrypted passwords leaked. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0114-VIC-EDUCATION |
| Target | Victorian Department of Education (Australia) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.14 |
| Type | Data leak |
| Damage | Students' names, school emails and encrypted passwords leaked |
| Cause | Unauthorized access to student data DB, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Australia's Victorian Department of Education notified parents that a third party had made unauthorized access to a DB of current and former students' personal data [Official]. The state has about 1,500 public schools and about 650,000 students, but it did not disclose the number affected [Reported].

## 2. Attack Techniques

- A third party accessed the student data DB, which included names, school names, year levels, school emails and (where applicable) encrypted passwords. [Official] ([BleepingComputer, Victorian Department of Education says hackers stole students' data (2026.1)](https://www.bleepingcomputer.com/news/security/victorian-department-of-education-notifies-parents-of-data-breach/))
- It said dates of birth, home addresses and phone numbers were not exposed. [Official] ([BleepingComputer, Victorian Department of Education says hackers stole students' data (2026.1)](https://www.bleepingcomputer.com/news/security/victorian-department-of-education-notifies-parents-of-data-breach/))
- It said it had identified the cause and removed the attack path, but did not say what it was. [Reported] ([BleepingComputer, Victorian Department of Education says hackers stole students' data (2026.1)](https://www.bleepingcomputer.com/news/security/victorian-department-of-education-notifies-parents-of-data-breach/))
- It reset all student passwords, making accounts unusable until new credentials are received. [Official] ([BleepingComputer, Victorian Department of Education says hackers stole students' data (2026.1)](https://www.bleepingcomputer.com/news/security/victorian-department-of-education-notifies-parents-of-data-breach/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: BleepingComputer, Privacy Guides weekly roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check external services that reach the student account DB and admin account access.
- **Password storage:** Store student account passwords with a strong salted hash, and have a bulk reset procedure in case of a leak.

## References

- BleepingComputer, Victorian Department of Education says hackers stole students' data (2026.1): https://www.bleepingcomputer.com/news/security/victorian-department-of-education-notifies-parents-of-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
