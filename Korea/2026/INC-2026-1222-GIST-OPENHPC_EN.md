# [Incident Record] GIST (광주과학기술원) (supercomputing center AI platform)

> Summary: 329 users' names, IDs, hashed passwords, contacts and affiliations. About 30 minutes of illegal access to copy the member database; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-GIST-OPENHPC |
| Target | GIST (광주과학기술원) (supercomputing center AI platform) |
| Category | Domestic |
| Occurred | 12.20 |
| Disclosed | 12.22 |
| Type | Member database copied |
| Damage | 329 users' names, IDs, hashed passwords, contacts and affiliations |
| Cause | About 30 minutes of illegal access to copy the member database; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- 12.20 17:45 to 18:15: An outside attacker entered the AI platform (OpenHPC) and copied the member database. [Reported]
- 12.21: Signs of the breach were found and suspicious accounts blocked. Admin credentials and server keys were replaced. [Reported]
- 12.22: The leak was confirmed and reported to the PIPC and others, and the network was cut. A notice followed on 12.24. [Reported]
- Former members are included. Whether the copy left the platform and whether research data was accessed are under investigation. [Reported]

## 2. Attack Techniques

- The attacker copied the member database. The intrusion method and flaw type are undisclosed. [Reported] ([DailySecu, GIST AI platform hacked (2026.12.26)](https://www.dailysecu.com/news/articleView.html?idxno=210497))
- Where we looked: DailySecu, Boannews, Cox News log, one web search. The GIST notice itself was not obtained.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Reissue admin accounts and server keys on compute platforms and review workspace access logs.
- **Former members:** Automatically delete account data once the retention period ends.

## References

- DailySecu, GIST AI platform hacked (2026.12.26): https://www.dailysecu.com/news/articleView.html?idxno=210497
- Boannews, GIST AI platform hacked (2026.12.26): https://www.boannews.com/news/articleView.html?idxno=148249

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
