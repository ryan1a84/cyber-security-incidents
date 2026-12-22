# [Incident Record] Golfzon County (골프존카운티) (golf course reservation server)

> Summary: Possible leak of 8 items including bookers' names, contact details and reservation data. Server accessed through an abnormal path and reservation data looked up (inferred); vulnerability remediated.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1203-GOLFZON-COUNTY |
| Target | Golfzon County (golf course reservation server) |
| Category | Domestic |
| Occurred | 12.1 |
| Disclosed | 12.3 |
| Type | Unauthorized server access |
| Damage | Possible leak of 8 items including bookers' names, contact details and reservation data |
| Cause | Server accessed through an abnormal path and reservation data looked up (inferred); vulnerability remediated |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-19 |

## 1. Incident Overview

- 12.1: The company noticed abnormal external server access and blocked it immediately. [Reported]
- 12.3: It announced that some customers' round date, tee time, course, player name, contact details, gender, profile image and green fee may have leaked (passwords and payment data excluded). [Official]
- 12.4: It finished blocking the attacking IP and access path and emergency remediation of the vulnerability, and reported to the PIPC and KISA; the time of compromise, number of affected customers and whether data was actually exfiltrated were not disclosed. [Reported]
- 12.15 (chain): Golf course solution vendor Golfzon Cloud (골프존클라우드) announced abnormal access to its business server on 12.3, which it noticed only on 12.14 and then blocked. Name (or nickname), mobile number, golf course used, date and time of play, companions and scores may have leaked, and Golfzon County was notified the same day. The vendor supplies solutions to about 200 golf courses nationwide; the number of affected customers was not disclosed. [Reported]
- 12.18: Whether the two incidents were by the same attacker or are technically linked is under investigation, it was reported. [Reported]

## 2. Attack Techniques

- The company presumed that an unidentified attacker accessed the server through an abnormal path and looked up some reservation data. [Official] ([Dailysecu (데일리시큐), [Exclusive] Golfzon County hacked… customer names, contacts and golf reservation data possibly leaked (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209945))
- It said it blocked the attacking IP and access path and finished emergency remediation of the vulnerability, which suggests a web/server vulnerability was exploited, but the specific vulnerability was not disclosed. [Reported] ([Dailysecu, [Exclusive] Golfzon County hacked… customer names, contacts and golf reservation data possibly leaked (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209945))

## 3. Prevention Checkpoints

- **Reservation server/API:** Review authentication and authorization checks on the reservation lookup API and externally exposed management functions. (based on inferred path)
- **Detection:** Catch bulk reservation lookups with per-account and per-IP thresholds and set alerts.
- **Reducing damage:** Keep warning users about smishing impersonating reservation confirmations or refunds.

## References

- Dailysecu, [Exclusive] Golfzon County hacked… customer names, contacts and golf reservation data possibly leaked (2026.12.4): https://www.dailysecu.com/news/articleView.html?idxno=209945
- Dailysecu (데일리시큐), Golfzon County and Golfzon Cloud hacked one after another… customer contacts, round schedules and companion data may have leaked (2026.12.18): https://www.dailysecu.com/news/articleView.html?idxno=210350

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
