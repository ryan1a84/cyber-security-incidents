# [Incident Record] Fastview (패스트뷰) (content distribution platform Viewus (뷰어스))

> Summary: CP partners' emails, member ID numbers and permission information; scale undisclosed. 36 minutes of unauthorized external access to the CP admin system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-FASTVIEW-VIEWUS |
| Target | Fastview (content distribution platform Viewus) |
| Category | Domestic |
| Occurred | 12.8 |
| Disclosed | 12.17 |
| Type | Unauthorized admin system access |
| Damage | CP partners' emails, member ID numbers and permission information; scale undisclosed |
| Cause | 36 minutes of unauthorized external access to the CP admin system; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-18 |

## 1. Incident Overview

- 12.8: For 36 minutes, from 2:45 p.m. to 3:21 p.m., member data in the CP (content provider) admin system was viewed through unauthorized external access. [Reported]
- 12.17: The leak of emails, member ID numbers, account types, permissions, status, affiliated partner companies and channel names was reported. The scale was not disclosed. [Reported]
- 12.17: The company said there were no traces of settlement accounts or passwords being viewed or changed and no impact on settlement. Whether content was tampered with is not in the notice. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The company blocked the attacker's account and access and terminated all existing login sessions. [Reported] ([Dailysecu (데일리시큐), Fastview content distribution platform Viewus hacked… partner admin account information leaked (2026.12.17)](https://www.dailysecu.com/news/articleView.html?idxno=210318))
- Where we looked: Dailysecu report, Boannews December list.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review account issuance and permission scope of the partner admin system, and block viewing of other partners' data.
- **Sessions:** Along with terminating all sessions after the incident, turn on second-factor authentication for admin accounts.

## References

- Dailysecu, Fastview content distribution platform Viewus hacked… partner admin account information leaked (2026.12.17): https://www.dailysecu.com/news/articleView.html?idxno=210318

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
