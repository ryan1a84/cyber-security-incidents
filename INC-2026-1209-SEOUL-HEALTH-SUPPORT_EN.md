# [Incident Record] Seoul Integrated Health Promotion Program Support Group (서울시 통합건강증진사업지원단) (website)

> Summary: 2,832 members including withdrawn ones, including password hashes. After logging in with an admin account, the attacker broke into the server and stole the DB and backups.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1209-SEOUL-HEALTH-SUPPORT |
| Target | Seoul Integrated Health Promotion Program Support Group (website) |
| Category | Domestic |
| Occurred | 12.2 |
| Disclosed | 12.9 |
| Type | Admin account takeover |
| Damage | 2,832 members including withdrawn ones, including password hashes |
| Cause | After logging in with an admin account, the attacker broke into the server and stole the DB and backups |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.2: Around 7 p.m., the attacker logged in with an admin account and downloaded the member list file. [Reported]
- 12.6: Between 6 and 10 p.m., the attacker broke into the website server and took the member DB and backup files; on 12.7, traces of attempts to crack the password hash values were found. [Reported]
- 12.8: The leak was confirmed; on 12.9 an apology was posted on the website and reports were made to the Personal Information Protection Commission (PIPC) and KISA. Data of 2,832 people includes name, ID, password (one-way hashed value), date of birth, email and mobile number. [Official]
- 12.9: Malicious files were removed, the admin password changed and all member passwords reset; server rebuild, admin access restriction and two-step authentication were announced. [Official]

## 2. Attack Techniques

- The first access was logging in with an admin account and downloading the member list file. How the admin account was obtained was not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Seoul Integrated Health Promotion Program Support Group hacked, personal data of 2,832 including withdrawn members leaked (2026.12.10)](https://www.dailysecu.com/news/articleView.html?idxno=210124))
- Second, the attacker broke into the website server and exfiltrated the member DB and backup files; malicious files were found on the server and removed. [Reported] ([Dailysecu, [Exclusive] Seoul Integrated Health Promotion Program Support Group hacked, personal data of 2,832 including withdrawn members leaked (2026.12.10)](https://www.dailysecu.com/news/articleView.html?idxno=210124))
- Traces of attempts to crack the leaked password hash values were found. [Reported] ([Dailysecu, [Exclusive] Seoul Integrated Health Promotion Program Support Group hacked, personal data of 2,832 including withdrawn members leaked (2026.12.10)](https://www.dailysecu.com/news/articleView.html?idxno=210124))

## 3. Prevention Checkpoints

- **Admin page:** Restrict admin access to designated IPs and apply two-step authentication.
- **Catching it earlier:** Alert on member list downloads by admin accounts and on creation of new files (web shells, etc.) on the server.
- **Reducing damage:** Destroy withdrawn members' data, and store passwords with a salted slow hash.

## References

- Dailysecu, [Exclusive] Seoul Integrated Health Promotion Program Support Group hacked, personal data of 2,832 including withdrawn members leaked (2026.12.10): https://www.dailysecu.com/news/articleView.html?idxno=210124

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
