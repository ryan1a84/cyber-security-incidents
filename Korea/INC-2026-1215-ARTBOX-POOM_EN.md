# [Incident Record] Artbox (아트박스) (online mall POOM (품))

> Summary: Names, IDs, contact info, hashed passwords of about 46,000 members. Member data accessed by an external attack bypassing web firewall filters.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-ARTBOX-POOM |
| Target | Artbox (online mall POOM) |
| Category | Domestic |
| Occurred | 12.9 |
| Disclosed | 12.15 |
| Type | Web vulnerability |
| Damage | Names, IDs, contact info, hashed passwords of about 46,000 members |
| Cause | Member data accessed by an external attack bypassing web firewall filters |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.9: Around 1 a.m., an external attacker bypassed the web application firewall (WAF) security filters and accessed POOM members' personal data. [Reported]
- 12.15: Announced that names, IDs, mobile numbers, emails, and one-way encrypted passwords of about 46,000 members were leaked, and reported to PIPC and KISA. [Reported]
- 12.15: Blocked the intrusion path and strengthened access authentication, and advised members to change their passwords and to change them on other sites using the same password. [Reported]

## 2. Attack Techniques

- An external attacker bypassed the web application firewall (WAF) security filters and accessed members' personal data. [Reported] ([Dailysecu (데일리시큐), Artbox online mall 'POOM' hacked… personal data of about 46,000 members leaked (2026.12.15)](https://www.dailysecu.com/news/articleView.html?idxno=210262))
- The specific bypass technique and whether a hash algorithm/salt was applied were not disclosed. [Reported] ([Dailysecu, Artbox online mall 'POOM' hacked… personal data of about 46,000 members leaked (2026.12.15)](https://www.dailysecu.com/news/articleView.html?idxno=210262))

## 3. Prevention Checkpoints

- **Shopping mall developers:** Do not rely only on the WAF; add input validation and authorization checks to the member data lookup function itself, and review source code based on the bypassed request patterns.
- **Security monitoring:** Detect bulk member data lookups and abnormal early-morning requests across both WAF logs and DB query logs.
- **Operations staff:** Store passwords with a salted slow hash (bcrypt etc.), and force password resets for affected members.

## References

- Dailysecu, Artbox online mall 'POOM' hacked… personal data of about 46,000 members leaked (2026.12.15): https://www.dailysecu.com/news/articleView.html?idxno=210262

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
