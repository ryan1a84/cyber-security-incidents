# [Incident Record] Ticketbay (티켓베이)

> Summary: About 16,000 people; names, user IDs, order history and performance titles. Abnormal external access to some APIs; details of the authentication/authorization weakness undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1024-TICKETBAY |
| Target | Ticketbay |
| Category | Domestic |
| Occurred | 10.21 |
| Disclosed | 10.24 |
| Type | Unauthorized API access |
| Damage | About 16,000 people; names, user IDs, order history and performance titles |
| Cause | Abnormal external access to some APIs; details of the authentication/authorization weakness undisclosed |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Abnormal external access to some APIs; details of the authentication/authorization weakness undisclosed
- 10.21: An external attacker abnormally accessed some APIs [Reported]
- Access path blocked, authentication and access-permission verification strengthened, security equipment added [Official]
- Reported to KISA and the PIPC; a "Check my leak details" feature provided [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu (데일리시큐) (10.26); Topstarnews (톱스타뉴스); search: Ticketbay API abnormal access cause — target API and vulnerability undisclosed; search: Ticketbay personal information leak API vulnerability circumstances; search: Ticketbay hacking 16,000 people abnormal access API authentication; search: Ticketbay Teamplus personal information leak cause access-permission verification

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing authentication and owner verification on APIs that return order history.

## References

- Topstarnews, Ticketbay leaks personal information of about 16,000 members (2026.10.24): https://www.topstarnews.net/news/articleView.html?idxno=16256641
- Dailysecu, Ticketbay hacking leaks personal information of 16,000 members (2026.10.26): https://www.dailysecu.com/news/articleView.html?idxno=209054

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
