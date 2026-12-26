# [Incident Record] en Inc. (job site operator, Japan)

> Summary: 222,409 user records and 1,722 companies, old data left in a dev environment. Stolen credentials used on a dev environment that still held real data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-EN-DEV-ENVIRONMENT |
| Target | en Inc. (job site operator, Japan) |
| Category | Overseas |
| Occurred | 12.7 confirmed |
| Disclosed | 12.17 |
| Type | Data leak |
| Damage | 222,409 user records and 1,722 companies, old data left in a dev environment |
| Cause | Stolen credentials used on a dev environment that still held real data |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Job site operator en confirmed unauthorized outside access to its development environment on December 7 and announced it on December 17. [Reported]
- 222,409 user records and 1,722 companies are affected. Most, 198,967, are bounced email addresses as of October 2019, while 23,371 contain names, addresses, phone numbers and emails. [Reported]

## 2. Attack Techniques

- The attacker entered the development environment with misused credentials. How they were exposed is undisclosed. [Reported] ([@IT, en leaks 220,000 personal records and data on 1,722 companies from dev environment (2026.12)](https://atmarkit.itmedia.co.jp/ait/articles/2612/21/news018.html))
- Production-derived data used for past testing and development had never been deleted. [Reported] ([@IT, en leaks 220,000 personal records and data on 1,722 companies from dev environment (2026.12)](https://atmarkit.itmedia.co.jp/ait/articles/2612/21/news018.html))
- Where we looked: @IT.

## 3. Prevention Checkpoints

- **No real data in dev:** Use only pseudonymized data in development and require approval for any original data.
- **Hunt for leftovers:** Regularly scan dev servers and storage for email and phone patterns and delete matches.
- **Protect dev accounts:** Apply multi-factor authentication and location limits to development environments too.

## References

- @IT, en leaks 220,000 personal records and data on 1,722 companies from dev environment (2026.12.21): https://atmarkit.itmedia.co.jp/ait/articles/2612/21/news018.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
