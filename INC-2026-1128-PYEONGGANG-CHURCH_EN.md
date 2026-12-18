# [Incident Record] Pyeonggang Jeil Church (평강제일교회) (member information and sermon archive servers)

> Summary: Member and staff information, including health information such as reasons for sick leave. Internal servers breached by exploiting a vulnerability in a server management program.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1128-PYEONGGANG-CHURCH |
| Target | Pyeonggang Jeil Church (member information and sermon archive servers) |
| Category | Domestic |
| Occurred | 11.11 |
| Disclosed | 11.28 |
| Type | Server management program vulnerability |
| Damage | Member and staff information, including health information such as reasons for sick leave |
| Cause | Internal servers breached by exploiting a vulnerability in a server management program |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.11: The attack began early in the morning, and from 17:51 to 21:07 data from the member information server and the sermon archive server was transferred externally. Additional exfiltration attempts from 11.17 to 24 all failed. [Reported]
- 11.25: The breach was recognized 14 days after the initial attack; on the 26th it was reported to KISA as a security incident and to the PIPC as a leak. [Reported]
- 11.28: A notice on the website said that members' names, dates of birth, contacts, addresses, church positions and baptism records; staff portal IDs, encrypted passwords and reasons for sick leave, etc.; visiting vehicle information; and sermon archive member information were leaked. The exact number of people is not given in the article. [Reported]

## 2. Attack Techniques

- An external attacker exploited a security vulnerability in the church's server management program to break into internal servers; the product name, version and vulnerability were not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Pyeonggang Jeil Church, with 70,000 members, hacked… personal information and even sensitive religious and health information leaked (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209828))
- The intrusion went undetected for about two weeks; the church reinstalled the server management program, removed backdoors and changed firewall policies. [Reported] ([Dailysecu, [Exclusive] Pyeonggang Jeil Church, with 70,000 members, hacked… personal information and even sensitive religious and health information leaked (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209828))

## 3. Prevention Checkpoints

- **Server management program:** Do not expose remote management tools directly to the internet; move them behind a VPN or allowed IPs and keep them on the latest version.
- **Outbound transfer detection:** Set alerts on large outbound transfers from the member DB server and on new processes or backdoor installation, to shorten the two-week detection gap.
- **Sensitive information:** Store health information such as staff sick leave reasons separately from the member information system and narrow access to HR staff.

## References

- Dailysecu, [Exclusive] Pyeonggang Jeil Church, with 70,000 members, hacked… personal information and even sensitive religious and health information leaked (2026.11.29): https://www.dailysecu.com/news/articleView.html?idxno=209828

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
