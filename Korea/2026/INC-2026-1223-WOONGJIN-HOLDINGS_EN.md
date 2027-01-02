# [Incident Record] Woongjin (웅진) (holding company, employee data)

> Summary: Name, employee number, work email and encrypted password of some current and former staff; scale undisclosed. Outside access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-WOONGJIN-HOLDINGS |
| Target | Woongjin (웅진) (holding company, employee data) |
| Category | Domestic |
| Occurred | 12.10 |
| Disclosed | 12.23 |
| Type | Unauthorized external access |
| Damage | Name, employee number, work email and encrypted password of some current and former staff; scale undisclosed |
| Cause | Outside access; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.10: The leak is estimated to have happened. [Reported]
- 12.23: A notice was posted. The server was isolated and routes and suspect IPs blocked. [Reported]
- It follows breaches at Woongjin Compass, Thinkbig and Freedlife within two months. [Reported]
- 12.31: The notice was revised to add encrypted passwords of work system (WPMS) accounts. All users' passwords were reset on 12.30. The encryption method is undisclosed. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([NBN TV, Woongjin holding company breached after affiliates (2026.12.24)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029727))
- Whether it is linked to the affiliates' breaches was not stated. [Reported] ([NBN TV, Woongjin holding company breached after affiliates (2026.12.24)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029727))
- Where we looked: NBN TV. The holding company's notice (no. 630) was not read directly.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check accounts and network links shared with affiliates.
- **Group-wide:** When one affiliate is breached, hunt the same IPs and malware in the rest.

## References

- NBN TV, Woongjin holding company breached after affiliates (2026.12.24): https://www.nbntv.co.kr/news/articleView.html?idxno=4029727
- NBN TV, Woongjin says names, phones and emails may have leaked (2026.12.24): https://www.nbntv.co.kr/news/articleView.html?idxno=4029728
- DailySecu, Woongjin staff account passwords also leaked (2027.1.1): https://www.dailysecu.com/news/articleView.html?idxno=210652

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
