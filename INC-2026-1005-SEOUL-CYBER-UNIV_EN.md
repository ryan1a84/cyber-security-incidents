# [Incident Record] Seoul Cyber University (서울사이버대학교) (Student and Staff Information)

> Summary: Student and staff academic records and contact details; encrypted resident registration numbers, passwords and account numbers. Undisclosed (member information posted on an external site; KISA notified the school).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1005-SEOUL-CYBER-UNIV |
| Target | Seoul Cyber University (Student and Staff Information) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.5 |
| Type | Data leak (path undisclosed) |
| Damage | Student and staff academic records and contact details; encrypted resident registration numbers, passwords and account numbers |
| Cause | Undisclosed (member information posted on an external site; KISA notified the school) |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.4: KISA notified the school that material appearing to be members' personal information had been posted on an external site. [Reported]
- 10.5: The school said that students' and staff members' names, student IDs, dates of birth, contact details, emails, addresses, departments and academic records were leaked, and that resident registration numbers, passwords and account numbers were leaked in encrypted form. [Reported]
- 10.5: It said it had formed an emergency task force, reported to the relevant authorities, and was investigating the exact scale. [Reported]

## 2. Attack Techniques

- KISA found member information posted on an external site and notified the school; the intrusion path was not disclosed. [Reported] ([Special Times (스페셜타임스) (Yonhap News (연합뉴스) photo), Signs of personal information leak at Seoul Cyber University (2026.10.5)](https://www.specialtimes.co.kr/news/articleView.html?idxno=470725))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: 2 web searches (Seoul Cyber University leak, cause); republished Yonhap News article

## 3. Prevention Checkpoints

- **Cause undisclosed:** Establish the leak path by first reviewing access logs of web services and administrator accounts that can reach the academic and member DBs.
- **Cause undisclosed:** Verify where the keys for the encrypted resident registration numbers and passwords are managed, and guide users to reset their passwords.

## References

- Special Times (Yonhap News photo), Signs of personal information leak at Seoul Cyber University (2026.10.5): https://www.specialtimes.co.kr/news/articleView.html?idxno=470725

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
