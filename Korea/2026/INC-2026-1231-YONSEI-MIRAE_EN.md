# [Incident Record] Yonsei University Mirae Campus (연세대학교 미래캠퍼스) (website, Wonju)

> Summary: Nine items incl. resident numbers, student IDs, contacts, addresses and basic academic records; scale undisclosed. Unauthorized access to the campus website; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-YONSEI-MIRAE |
| Target | Yonsei University Mirae Campus (연세대학교 미래캠퍼스) (website, Wonju) |
| Category | Domestic |
| Occurred | 12.29 |
| Disclosed | 12.31 |
| Type | Web service intrusion |
| Damage | Nine items incl. resident numbers, student IDs, contacts, addresses and basic academic records; scale undisclosed |
| Cause | Unauthorized access to the campus website; method undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.29 about 04:30–11:57: The website was accessed without permission for about seven and a half hours. [Reported]
- 12.31: The leak was confirmed in an apology notice. It was reported to the education ministry and PIPC, and Wonju police were asked to investigate. [Reported]
- People can check their own leaked items from 10:00 on 1.5. [Reported]
- Whether the attacker is the same as in the Sinchon campus case (INC-2026-1224-YONSEI-UNIV-2) is unconfirmed. [Reported]

## 2. Attack Techniques

- The method and flaw are undisclosed. The server was isolated and the attacking IP blocked. [Reported] ([DailySecu, Yonsei Mirae Campus confirms a breach (2027.1.1)](https://www.dailysecu.com/news/articleView.html?idxno=210651))
- Where we looked: DailySecu, Boannews, a tracking site. The university notice was not read directly.

## 3. Prevention Checkpoints

- **Website:** Move resident numbers and academic records off the web server and keep lookup rights minimal. (based on inferred path)
- **Across campuses:** When one campus is breached, hunt the same IPs and web shells at the others right away.

## References

- DailySecu, Yonsei Mirae Campus confirms a breach (2027.1.1): https://www.dailysecu.com/news/articleView.html?idxno=210651
- Boannews, a run of breach notices on the last day of the year (2026.12.31): https://www.boannews.com/news/articleView.html?idxno=148384

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
