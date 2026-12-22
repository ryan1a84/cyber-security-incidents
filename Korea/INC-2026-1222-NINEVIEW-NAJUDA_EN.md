# [Incident Record] NineView (나인뷰) (stock education platform Najuda / Najuda School)

> Summary: 12 fields of 7,017 members leaked. A course board search flaw was used to query the member DB without authorization.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-NINEVIEW-NAJUDA |
| Target | NineView (나인뷰) (stock education platform Najuda / Najuda School) |
| Category | Domestic |
| Occurred | 12.17 |
| Disclosed | 12.22 |
| Type | Board search flaw exploited |
| Damage | 7,017 members; name, ID, date of birth, email and 12 fields in all |
| Cause | Course board search flaw used to query the member DB without authorization |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-23 |

## 1. Incident Overview

- 12.17 22:35 to 12.18 11:00: The member DB of the two sites Najuda and Najuda School was queried without authorization. [Reported]
- Leaked: name, ID, nickname, email, date of birth, member number, sign-up time, last login, grade, withdrawal and purchase status for 7,016 members, plus 1 stored separately. Cash-receipt contacts of 6,787 bank-transfer members (7,055 records) were also exposed. Passwords, cards and bank accounts were not included. [Reported]
- 12.22: The company apologized. It closed the flaw, fixed 198 places with similar code, preserved access logs and reported to the authorities. [Reported]

## 2. Attack Techniques

- The attacker used a security flaw in the course board search function of the two sites to query the member DB without authorization. The flaw type was not disclosed. [Reported] ([NBNTV, 나인뷰, 나주다 스쿨 해킹···회원 7017명 개인정보 유출 (2026.12.22)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029552))
- Search input reaching a DB query, and 198 places of similar code being fixed, suggest an SQL injection type flaw. [Inferred] ([NBNTV, same article](https://www.nbntv.co.kr/news/articleView.html?idxno=4029552))
- The company added Tor blocking and login attempt limits. [Reported]
- Where we looked: NBNTV report, Dailysecu and Boannews lists. The company's apology notice itself was not obtained.

## 3. Prevention Checkpoints

- **Search function:** Pass board search terms to the DB only via bound queries, and check all code with the same pattern at once. (based on inferred path)
- **Detection:** Alert at once when the search API returns member table data. This querying went on for over 12 hours.

## References

- NBNTV, 나인뷰, 나주다 스쿨 해킹···회원 7017명 개인정보 유출 (2026.12.22): https://www.nbntv.co.kr/news/articleView.html?idxno=4029552

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
