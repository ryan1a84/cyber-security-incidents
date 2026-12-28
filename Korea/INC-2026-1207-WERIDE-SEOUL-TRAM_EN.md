# [Incident Record] WeRide (위라이드) (Seoul Tram website)

> Summary: Members' names, emails, phones and encrypted passwords, some addresses, bookings and refunds possibly leaked. Unauthorized files installed on the server; path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-WERIDE-SEOUL-TRAM |
| Target | WeRide (위라이드) (Seoul Tram website) |
| Category | Domestic |
| Occurred | 2026.6 |
| Disclosed | 12.7 |
| Type | Web service intrusion |
| Damage | Members' names, emails, phones and encrypted passwords, some addresses, bookings and refunds possibly leaked |
| Cause | Unauthorized files installed on the server; path under investigation |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- About June: The first traces appeared. Unauthorized files were found on 12.4 and reported to KISA. [Reported]
- 12.7: Notices were posted in Korean, English and Chinese. Whether foreign tourists are included is being checked. [Reported]
- No record of member data being downloaded has been found so far. [Reported]

## 2. Attack Techniques

- Some of the unauthorized files ran on the server. Their type and the intrusion method are undisclosed. [Reported] ([Daily Secu, Seoul Tram operator WeRide website breached (2026.12.28)](https://www.dailysecu.com/news/articleView.html?idxno=210535))
- They may have been web shells. [Inferred] ([Daily Secu, Seoul Tram operator WeRide website breached (2026.12.28)](https://www.dailysecu.com/news/articleView.html?idxno=210535))
- Where we looked: Daily Secu (citing the company notice).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Compare web folder files daily to catch new executables.
- **Upload folders:** Block script execution. (based on the inferred path)

## References

- Daily Secu, Seoul Tram operator WeRide website breached (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210535

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
