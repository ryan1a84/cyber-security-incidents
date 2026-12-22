# [Incident Record] Signal Talk (Maru-Jan, Japan)

> Summary: Emails and passwords of 1.85 million members. Abuse of an admin system function.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1107-SIGNALTALK |
| Target | Signal Talk (Maru-Jan, Japan) |
| Category | Overseas Game Company |
| Occurred | 11.4 |
| Disclosed | 11.7 |
| Type | - |
| Damage | Emails and passwords of 1.85 million members |
| Cause | Abuse of an admin system function |
| Impact Scale | - |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Abuse of admin functions: at Maru-Jan, an admin system function was abused and the emails and passwords of all 1.85 million members were taken; at Good Smile Company, after admin privileges were taken over, card-skimming code was planted on the payment page, exposing the full card numbers and CVCs of 2,800 people [Official].

## 2. Attack Techniques

- Data containing member information was downloaded externally up to around 15:00 on November 4. [Official] ([Signal Talk press release, Apology for leak of Maru-Jan member information (2026.11.7)](https://www.tv-tokyo.co.jp/plus/external-pr/entry/305186.html))
- On November 6 it announced 'temporary maintenance due to a cyberattack' and blocked logins. [Reported] ([issoh tech blog, Summary of Maru-Jan unauthorized access (2026.11)](https://www.issoh.co.jp/tech/details/19473/))
- After identifying the intrusion path and fixing the abused point, it resumed service at 16:00 on November 7. [Official] ([Signal Talk press release, Apology for leak of Maru-Jan member information (2026.11.7)](https://www.tv-tokyo.co.jp/plus/external-pr/entry/305186.html))
- The password storage method (plaintext or hash) was not disclosed. [Reported] ([ScanNetSecurity, Maru-Jan member information leak (2026.11.13)](https://scan.netsecurity.ne.jp/article/2026/11/13/56779.html))
- It said it would continue reviewing servers, admin systems and work PCs and investigating additional vulnerabilities. [Official] ([Signal Talk press release, Apology for leak of Maru-Jan member information (2026.11.7)](https://www.tv-tokyo.co.jp/plus/external-pr/entry/305186.html))

## 3. Prevention Checkpoints

- **Admin system:** Require separate approval and access restrictions for the full member download function.
- **Bulk downloads:** Alert immediately on bulk downloads of member data from the admin system.
- **Password storage:** Confirm that member passwords are stored as one-way hashes, not plaintext.

## References

- ScanNetSecurity, Maru-Jan member information leak (2026.11.13): https://scan.netsecurity.ne.jp/article/2026/11/13/56779.html
- Signal Talk press release, Apology for leak of Maru-Jan member information (2026.11.7): https://www.tv-tokyo.co.jp/plus/external-pr/entry/305186.html
- issoh tech blog, Summary of Maru-Jan unauthorized access (2026.11): https://www.issoh.co.jp/tech/details/19473/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
