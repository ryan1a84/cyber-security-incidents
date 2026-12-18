# [Incident Record] Avalon Education (아발론교육) (Website)

> Summary: Unused accounts of closed campuses and past recruitment information; scale undisclosed. External hacking of the website; attack path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1203-AVALON-EDU |
| Target | Avalon Education (Website) |
| Category | Domestic |
| Occurred | 11.24 |
| Disclosed | 12.3 |
| Type | Website hacking |
| Damage | Unused accounts of closed campuses and past recruitment information; scale undisclosed |
| Cause | External hacking of the website; attack path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.24: The company found traces of external hacking on part of its website and, after investigation, confirmed a personal information leak. [Reported]
- 12.3: It posted a leak notice and apology on its website. Affected are unused accounts (user ID, membership level, and in some cases name and encrypted password) of campuses that ceased operating between 2004 and 2016, and past recruitment information (application number, department code, attachment file name). [Official]
- 12.4: It disclosed that it had blocked the attack path, remediated the vulnerability, replaced the server, blocked logins to the affected accounts and reported to KISA, and explained that information on current students and parents and raw resident registration numbers were not leaked. [Reported]

## 2. Attack Techniques

- The company said only that there was external hacking and did not disclose the specific attack path. It was pointed out that member information of campuses closed 10–22 years earlier remained in the system. [Reported] ([Dailysecu (데일리시큐), Avalon Education hacked, even member information of campuses closed 10–22 years ago leaked (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209950))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; company notice (not checked directly)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Along with checking the website for web vulnerabilities, purge personal information whose purpose has ended, such as data on closed campuses and past recruitment.
- **Academies and education companies:** Store long-unused accounts separately or delete them to reduce exposure in a breach.

## References

- Dailysecu, Avalon Education hacked, even member information of campuses closed 10–22 years ago leaked (2026.12.4): https://www.dailysecu.com/news/articleView.html?idxno=209950

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
