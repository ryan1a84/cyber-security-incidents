# [Incident Record] Capcom (Japan)

> Summary: 11.77 million records; passwords of 196 accounts changed. Unauthorized access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1022-CAPCOM |
| Target | Capcom (Japan) |
| Category | Overseas Game Company |
| Occurred | 10.19 |
| Disclosed | 10.22 |
| Type | - |
| Damage | 11.77 million records; passwords of 196 accounts changed |
| Cause | Unauthorized access; path undisclosed |
| Impact Scale | - |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Large member DBs: Capcom had 11.77 million records, and Hange (한게) suffered damage severe enough that it gave up on recovery and ended its service early [Official]. Neither disclosed the intrusion path.

## 2. Attack Techniques

- On October 19 it found traces of abnormal access, blocked it immediately and confirmed the breach the same day. [Official] ([SmartScope, Summary of CAPCOM ID unauthorized access (based on Capcom's 10.22 notice) (2026.10)](https://smartscope.blog/blog/capcom-id-unauthorized-access-data-breach-checking-if-2026/))
- An investigation on October 20 confirmed that passwords of 196 accounts had been changed without authorization. [Official] ([SmartScope, Summary of CAPCOM ID unauthorized access (based on Capcom's 10.22 notice) (2026.10)](https://smartscope.blog/blog/capcom-id-unauthorized-access-data-breach-checking-if-2026/))
- Leaked items included account creation date, last login date/time and IP, and login count. [Official] ([SmartScope, Summary of CAPCOM ID unauthorized access (based on Capcom's 10.22 notice) (2026.10)](https://smartscope.blog/blog/capcom-id-unauthorized-access-data-breach-checking-if-2026/))
- It said it had identified and responded to the attack method but did not disclose the details. [Reported] ([SmartScope, Summary of CAPCOM ID unauthorized access (based on Capcom's 10.22 notice) (2026.10)](https://smartscope.blog/blog/capcom-id-unauthorized-access-data-breach-checking-if-2026/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review external paths reaching the member DB and admin account privileges.
- **Password changes:** Detect unauthorized password changes concentrated across multiple accounts as a group.

## References

- ScanNetSecurity, Capcom CAPCOM ID unauthorized access (2026.10.27): https://scan.netsecurity.ne.jp/article/2026/10/27/56585.html
- SmartScope, Summary of CAPCOM ID unauthorized access (based on Capcom's 10.22 notice) (2026.10): https://smartscope.blog/blog/capcom-id-unauthorized-access-data-breach-checking-if-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
