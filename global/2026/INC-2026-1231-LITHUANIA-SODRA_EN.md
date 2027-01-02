# [Incident Record] Sodra (state social insurance fund, online accounts, Lithuania)

> Summary: About 5,550 accounts accessed; about 1,450 income and insurance statements leaked. Online accounts entered with personal identity codes.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-LITHUANIA-SODRA |
| Target | Sodra (state social insurance fund, online accounts, Lithuania) |
| Category | Overseas |
| Occurred | 12.29–12.30 |
| Disclosed | 12.31 |
| Type | Unauthorized access |
| Damage | About 5,550 accounts accessed; about 1,450 income and insurance statements leaked |
| Cause | Online accounts entered with personal identity codes |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.29–12.30: Accounts were entered from an Estonian IP with personal identity codes. It was found and stopped on 12.30. [Reported]
- Statements may hold names, contributions, insurance periods and income. [Reported]
- The fund said pensions and benefits would be paid on time. [Reported]

## 2. Attack Techniques

- How the codes were obtained, and why they were enough to open the pages, was not explained. [Reported] ([GSC Flashpoint, Sodra Cyberattack in Lithuania: 5,550 Accounts Accessed (2026.12.31)](https://www.gscentre.eu/post/flashpoint-lithuania-sodra-cyberattack-2026-12-31))
- Where we looked: GSC Flashpoint, HOL.

## 3. Prevention Checkpoints

- **ID-number login:** Remove pages that open with an ID number alone and add a second factor. (based on inferred path)
- **Detection:** Block one IP opening many people's accounts in turn.

## References

- GSC Flashpoint, Sodra Cyberattack in Lithuania: 5,550 Accounts Accessed (2026.12.31): https://www.gscentre.eu/post/flashpoint-lithuania-sodra-cyberattack-2026-12-31

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
