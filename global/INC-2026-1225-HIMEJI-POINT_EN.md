# [Incident Record] Himeji City (Himeji Point user management system, Japan)

> Summary: 5,684 user records and 67 inquiries leaked, 1,009 points exchanged fraudulently. Rogue admin account created through a flaw in an external data API.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-HIMEJI-POINT |
| Target | Himeji City (Himeji Point user management system, Japan) |
| Category | Overseas |
| Occurred | 12.17 |
| Disclosed | 12.25 |
| Type | Supply chain |
| Damage | 5,684 user records and 67 inquiries leaked, 1,009 points exchanged fraudulently |
| Cause | Rogue admin account created through a flaw in an external data API |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The point system is run by xID for the city. Parents earn points for their children's use of an online learning service. [Official]
- 12.17: A rogue admin account was created and data taken. 12.18: The ID linkage function was abused to exchange points. [Official]
- 12.22: Suspicious requests were found and the link was cut. It was disclosed on 12.25. [Official]
- Names, addresses, birth dates, gender and emails are included. The fraud covered 16 exchanges on 2 accounts. [Official]

## 2. Attack Techniques

- The cause was a flaw in an API used to pull data from the service platform. [Official] ([Himeji City, notice on Himeji Point unauthorized access (2026.12.25)](https://www.city.himeji.lg.jp/shisei/0000035034.html))
- The attacker created a new admin account and logged in. The flaw type is undisclosed. [Official] ([Himeji City, notice on Himeji Point unauthorized access (2026.12.25)](https://www.city.himeji.lg.jp/shisei/0000035034.html))
- Where we looked: Himeji City notice, @SOHO explainer. The body of the xID notice could not be read.

## 3. Prevention Checkpoints

- **Admin account creation:** Remove account creation rights from external APIs and alert at once on new admin accounts.
- **Point exchange:** Hold exchanges for a while after an ID linkage changes.

## References

- Himeji City, notice on Himeji Point unauthorized access (2026.12.25): https://www.city.himeji.lg.jp/shisei/0000035034.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
