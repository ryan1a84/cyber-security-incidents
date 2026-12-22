# [Incident Record] Sunwoo (선우) (marriage matchmaking service Couple.net (커플닷넷))

> Summary: Member profile photos altered/deleted, matching records lost. External hacking, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0306-SUNWOO-COUPLENET |
| Target | Sunwoo (marriage matchmaking service Couple.net) |
| Category | Domestic |
| Occurred | 3.4 |
| Disclosed | 3.6 |
| Type | System compromise |
| Damage | Member profile photos altered/deleted, matching records lost |
| Cause | External hacking, intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 3.4: An external hacking attack arbitrarily changed or deleted member profile photos, and matching records and text message history disappeared. [Reported]
- 3.6: The company notified members by email and text a total of six times. [Reported]
- 3.16: A notice was posted on the Couple.net website. Early on, a possible leak of about 3,000 members' phone numbers was raised, but the company explained that an AWS security analysis found no sign the member DB was exfiltrated. [Reported]
- 3.17: It was reported that photos of some members who joined in the last 30–45 days had no backup and would be hard to restore. Servers were isolated, then inspection and recovery proceeded. [Reported]

## 2. Attack Techniques

- The company acknowledged that some data was damaged by an external hacking attack and isolated its servers right after the incident. The specific attack method was not disclosed. [Reported] ([Korea Daily (미주중앙일보), Article on marriage agency Sunwoo hacking damage (2026.3.17)](https://www.koreadaily.com/article/20260317221946100))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Korea Daily; Korean media search (no related reports found)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check whether admin functions that can change profile/matching data and the cloud (AWS) account have multi-factor authentication and access IP restrictions.
- **Cause undisclosed:** Keep daily immutable backups of member photos and matching records so they can be restored even after data tampering or deletion attacks.

## References

- Korea Daily, Article on marriage agency Sunwoo hacking damage (2026.3.17): https://www.koreadaily.com/article/20260317221946100

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
