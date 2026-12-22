# [Incident Record] Gojin Motors (고진모터스) (official Audi dealer internal servers)

> Summary: Some internal servers infected; possible customer data leak under investigation. Ransomware infection and unauthorized external access on internal servers (path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0909-GOJIN-MOTORS |
| Target | Gojin Motors (official Audi dealer internal servers) |
| Category | Domestic |
| Occurred | 9.6 |
| Disclosed | 9.9 |
| Type | Ransomware |
| Damage | Some internal servers infected; possible customer data leak under investigation |
| Cause | Ransomware infection and unauthorized external access on internal servers (path undisclosed) |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 9.6: The company notified customers that it had confirmed unauthorized external access, including a ransomware infection, on some internal servers. [Reported]
- 9.9: It was reported that the company was investigating a possible leak of customers' names, dates of birth, addresses, mobile numbers, emails, vehicle and contract information, and judged the likelihood of exfiltration to be low because there was no large-volume traffic. [Reported]
- 9.9: The company cut off the server network, reported to KISA and the PIPC, and posted notices by text message and on its website. [Reported]

## 2. Attack Techniques

- Some internal servers were infected with ransomware and accessed without authorization from outside, but the intrusion path and ransomware type were not identified. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Gojin Motors confirms ransomware infection and unauthorized external access (2026.9.9)](https://www.dailysecu.com/news/articleView.html?idxno=208372))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; Asia Today (search results); Job Post (search results)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review externally reachable remote access, VPN and management services, and segment the server network by business unit. (based on inferred path)
- **Cause undisclosed:** Keep offline backups of customer and contract DBs and encrypt them, to manage recovery and leak scope in a ransomware infection.

## References

- Dailysecu, [Exclusive] Gojin Motors confirms ransomware infection and unauthorized external access… investigating possible customer personal data leak (2026.9.9): https://www.dailysecu.com/news/articleView.html?idxno=208372

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
