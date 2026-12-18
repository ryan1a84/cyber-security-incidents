# [Incident Record] Free Telecom (프리텔레콤) (MVNO Freeti (프리티))

> Summary: 57,731 people. Customer DB accessed via a business system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1205-FREETELECOM |
| Target | Free Telecom (MVNO Freeti) |
| Category | Domestic |
| Occurred | 11.30 |
| Disclosed | 12.5 |
| Type | Via business system |
| Damage | 57,731 people |
| Cause | Customer DB accessed via a business system |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- The customer DB was accessed without authorization via a business system. The structure appears to have allowed direct queries from the business system to the customer DB [Inferred]. Resident registration numbers, account and card numbers were encrypted [Official].

## 2. Attack Techniques

- After the breach on November 30, the leak was confirmed on December 1 while analyzing server access logs. [Official] ([Dailysecu (데일리시큐), MVNO Free Telecom hack leaks data of 57,731 people (2026.12.5)](https://www.dailysecu.com/news/articleView.html?idxno=209971))
- The DB was queried via the business system and the data exfiltrated; the company blocked the attack IPs and access path. [Official] ([Dailysecu, MVNO Free Telecom hack leaks data of 57,731 people (2026.12.5)](https://www.dailysecu.com/news/articleView.html?idxno=209971))
- Besides website member data, billing payment information and self-activation order information were also viewed. [Official] ([Dailysecu, MVNO Free Telecom hack leaks data of 57,731 people (2026.12.5)](https://www.dailysecu.com/news/articleView.html?idxno=209971))
- The type of business system and the path into it were not disclosed. [Reported] ([Dailysecu, MVNO Free Telecom hack leaks data of 57,731 people (2026.12.5)](https://www.dailysecu.com/news/articleView.html?idxno=209971))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review the external access paths and accounts of business systems that query the customer DB.
- **Business system queries:** Detect bulk queries and exports of the customer DB from business systems. (based on inferred path)

## References

- Dailysecu, Free Telecom leak (2026.12.5): https://www.dailysecu.com/news/articleView.html?idxno=209971

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
