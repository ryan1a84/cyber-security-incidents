# [Incident Record] Mitsumore (미쓰모아) (quote matching platform, Japan)

> Summary: Up to 366,850 customer records. Login and lookup via a vulnerability in the business schedule display function; unauthorized logins to 201 accounts.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-MITSUMORE |
| Target | Mitsumore (quote matching platform, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.16 |
| Type | Data leak |
| Damage | Up to 366,850 customer records |
| Cause | Login and lookup via a vulnerability in the business schedule display function; unauthorized logins to 201 accounts |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Quote matching platform Mitsumore first announced unauthorized access on November 16 and later released investigation results [Official].
- Up to 366,850 customer records may have been leaked [Reported].

## 2. Attack Techniques

- The attacker exploited a vulnerability in the function that shows businesses' available booking schedules to log in to accounts and take information. [Official] ([ScanNetSecurity, Mitsumore: unauthorized access exploiting a vulnerability (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/27/56913.html))
- Before that, there were unauthorized logins to 201 accounts using IDs and passwords apparently obtained elsewhere. [Official] ([ScanNetSecurity, Mitsumore: unauthorized access exploiting a vulnerability (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/27/56913.html))

## 3. Prevention Checkpoints

- **Authorization for public functions:** Check that functions usable without login, such as schedule display, do not return account information or sessions.
- **Credential stuffing:** Group login attempts to multiple accounts from the same source and block them.
- **Lookup cap:** Set a cap on the number of customer records each account can look up.

## References

- ScanNetSecurity, Mitsumore: unauthorized access exploiting a vulnerability (2026.11.27): https://scan.netsecurity.ne.jp/article/2026/11/27/56913.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
