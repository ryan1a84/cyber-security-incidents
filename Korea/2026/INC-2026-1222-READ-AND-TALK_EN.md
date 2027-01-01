# [Incident Record] Read&Talk (리드앤톡) (English learning program)

> Summary: Possible leak of student, center director and teacher members' ID, name, contacts and hashed password. Illegal server access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-READ-AND-TALK |
| Target | Read&Talk (리드앤톡) (English learning program) |
| Category | Domestic |
| Occurred | 11.25 |
| Disclosed | 12.22 |
| Type | Illegal server access |
| Damage | Members' ID, name, email, mobile, hashed password and 6 fields; scale undisclosed |
| Cause | Server breached by illegal outside access; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-23 |

## 1. Incident Overview

- 11.25: The server was breached by illegal outside access. It was noticed on 12.17. [Reported]
- Possibly leaked: ID, member grade, name, email, mobile and hashed password. The number affected and whether minors are included were not disclosed. [Reported]
- Members were told access would be blocked unless they change passwords by 23:59 on 12.24. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Dailysecu, 영어교육 플랫폼 리드앤톡 해킹 사고…회원 개인정보 노출 우려 (2026.12.22)](https://www.dailysecu.com/news/articleView.html?idxno=210416))
- Where we looked: Dailysecu report. The company notice itself was not obtained.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review server access logs daily. It took 22 days from breach to notice.
- **Passwords:** Store passwords only as salted slow hashes (bcrypt etc.).

## References

- Dailysecu, 영어교육 플랫폼 리드앤톡 해킹 사고…회원 개인정보 노출 우려 (2026.12.22): https://www.dailysecu.com/news/articleView.html?idxno=210416

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
