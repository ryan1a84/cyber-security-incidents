# [Incident Record] Plus Company (덧셈컴퍼니) (tax refund platform Dutsem)

> Summary: Customers: names, phones, refund amounts; for some, account numbers, payment data and forms; scale undisclosed. Two unauthorized outside connections; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1230-DUTSEM |
| Target | Plus Company (덧셈컴퍼니) (tax refund platform Dutsem) |
| Category | Domestic |
| Occurred | 12.16 |
| Disclosed | 12.30 |
| Type | Unauthorized access |
| Damage | Customers: names, phones, refund amounts; for some, account numbers, payment data and forms; scale undisclosed |
| Cause | Two unauthorized outside connections; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.16 and 12.22: Member data was viewed through outside connections. [Reported]
- 12.28: The company confirmed the leak, 12 days after the first access. [Reported]
- It texted customers from 12.29 and posted a notice on 12.30. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([CNB News, Plus Company data leak (2026.12.31)](https://www.cnbnews.com/news/articleView.html?idxno=1030873))
- The company says it will review all access rights and restrict admin logins. [Reported] ([CNB News, Plus Company data leak (2026.12.31)](https://www.cnbnews.com/news/articleView.html?idxno=1030873))
- Where we looked: CNB News, a tracking site.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check admin page IPs and bulk member lookups.
- **Refund forms:** Delete forms and account numbers once the refund is done.

## References

- CNB News, Plus Company data leak (2026.12.31): https://www.cnbnews.com/news/articleView.html?idxno=1030873

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
