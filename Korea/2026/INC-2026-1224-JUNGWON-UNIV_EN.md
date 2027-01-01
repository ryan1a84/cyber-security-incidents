# [Incident Record] Jungwon University (중원대학교) (academic database)

> Summary: Suspected leak incl. resident registration and account numbers, guardians and passwords; scale undisclosed. An outside server queried the academic database; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-JUNGWON-UNIV |
| Target | Jungwon University (중원대학교) (academic database) |
| Category | Domestic |
| Occurred | 12.22 (noticed) |
| Disclosed | 12.24 |
| Type | Unauthorized database query |
| Damage | Suspected leak incl. resident registration and account numbers, guardians and passwords; scale undisclosed |
| Cause | An outside server queried the academic database; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.22 10:37: Access logs of the academic database showed an outside server reading personal data. [Official]
- 12.24: The university posted a notice and apology. It reported to the Ministry of Education and the PIPC. [Official]
- Items: name, resident registration number, phone, email, address, account number, guardian data, photo, ID and password. [Official]

## 2. Attack Techniques

- An outside server read personal data in the academic database. How it reached the database is undisclosed. [Official] ([Jungwon University notice on suspected personal data leak (2026.12.24)](https://www.jwu.ac.kr/boards/notice/25748))
- Where we looked: Jungwon University notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First cut down the servers and accounts that can reach the academic database.
- **Database logs:** Alert at once on queries from unknown IPs.

## References

- Jungwon University notice on suspected personal data leak (2026.12.24): https://www.jwu.ac.kr/boards/notice/25748

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
