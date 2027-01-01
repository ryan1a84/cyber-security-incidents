# [Incident Record] FriendliAI (프렌들리AI) (Friendli Suite AI inference platform)

> Summary: Customer emails, names, API key creation times and usage; scale undisclosed. Production system entered through a flaw in third-party open-source software.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-FRIENDLIAI-SUITE |
| Target | FriendliAI (프렌들리AI) (Friendli Suite AI inference platform) |
| Category | Domestic |
| Occurred | 12.17 |
| Disclosed | 12.28 |
| Type | Vulnerability exploitation |
| Damage | Customer emails, names, API key creation times and usage; scale undisclosed |
| Cause | Production system entered through a flaw in third-party open-source software |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.17: The attacker entered the production system and copied customer data out. [Reported]
- 12.22: The company confirmed it, blocked access, reported to the PIPC and told customers. [Reported]
- Passwords, API key values and uploaded customer models did not leak. [Reported]

## 2. Attack Techniques

- A flaw in third-party open-source software was exploited. Its name is undisclosed. [Reported] ([AI Times, FriendliAI customer data leak (2026.12.28)](https://www.aitimes.com/news/articleView.html?idxno=218923))
- Where we looked: AI Times.

## 3. Prevention Checkpoints

- **Open source:** List open-source components on production servers and match them daily against known flaws.
- **Outbound traffic:** Limit outbound traffic from production to an allowlist.

## References

- AI Times, FriendliAI customer data leak (2026.12.28): https://www.aitimes.com/news/articleView.html?idxno=218923

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
