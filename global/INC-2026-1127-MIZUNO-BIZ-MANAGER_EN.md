# [Incident Record] Mizuno (public sports facility system BIZ MANAGER; Osaka, Tochigi and others, Japan)

> Summary: About 55,000 users of 80 facilities: names, birth dates, contacts, addresses. Unauthorized admin logins; how accounts were obtained is undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-MIZUNO-BIZ-MANAGER |
| Target | Mizuno (public sports facility system BIZ MANAGER; Osaka, Tochigi and others, Japan) |
| Category | Overseas |
| Occurred | 11.25 (confirmed) |
| Disclosed | 11.27 |
| Type | Admin console intrusion |
| Damage | About 55,000 users of 80 facilities: names, birth dates, contacts, addresses |
| Cause | Unauthorized admin logins; how accounts were obtained is undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- Unauthorized logins were confirmed on 11.25. The count grew from 21,217 at 2 facilities (11.27) to about 55,000 at 80 (12.2). [Reported]
- It includes 13,015 at Nikkan Arena Tochigi and 8,202 at the Numazu gymnasium. A leak of 30 Osaka park event applicants is confirmed. [Official]
- Card and bank data are not stored. [Reported]

## 2. Attack Techniques

- A third party logged in to the admin screen, viewed members and downloaded CSV files. [Reported] ([ScanNetSecurity, BIZ MANAGER unauthorized access, 80 facilities (2026.12.16)](https://scan.netsecurity.ne.jp/article/2026/12/16/57065.html))
- The company deleted the abused accounts and fixed the IP check. How the accounts were abused is undisclosed. [Reported] ([ACT, BIZ MANAGER case grows to 80 facilities (2026.12.3, citing the second report)](https://act1.co.jp/2026-12-03-08/))
- Where we looked: Osaka release, ScanNetSecurity, ACT. The Mizuno notices were not read.

## 3. Prevention Checkpoints

- **Admin screen:** Put MFA on every facility account and require approval for CSV downloads.
- **Per-facility rights:** Keep one facility account from seeing other facilities' members.

## References

- Osaka Prefecture, leak of Fukakita Park event applicants (2026.12.25): https://www.pref.osaka.lg.jp/hodo/fumin/o130140/prs_50778.html
- ScanNetSecurity, BIZ MANAGER unauthorized access, 80 facilities (2026.12.16): https://scan.netsecurity.ne.jp/article/2026/12/16/57065.html
- ACT, BIZ MANAGER case grows to 80 facilities (2026.12.3, citing the second report): https://act1.co.jp/2026-12-03-08/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
