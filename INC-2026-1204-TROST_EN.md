# [Incident Record] Dain (다인) (counseling platform Trost (트로스트))

> Summary: Members' counseling records and psychiatric treatment history; counselors' resident registration numbers and bank accounts. Viewed and exfiltrated through illegal access by an outside attacker (path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-TROST |
| Target | Dain (counseling platform Trost) |
| Category | Domestic |
| Occurred | 11.26 |
| Disclosed | 12.4 |
| Type | Illegal system access |
| Damage | Members' counseling records and psychiatric treatment history; counselors' resident registration numbers and bank accounts |
| Cause | Viewed and exfiltrated through illegal access by an outside attacker (path undisclosed) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.26: For five days through November 30, an outside attacker illegally accessed the Trost system and viewed and exfiltrated personal data. [Reported]
- 12.1: The company detected the breach and blocked all access to the service. [Reported]
- 12.2: It reported the breach to KISA. [Reported]
- 12.4: It posted notices for members and counselors on its website, announcing the leak of members' basic data and concerns, psychiatric treatment history, counselor notes and emotion diaries, data of withdrawn members, data of corporate clients' employees, and some counselors' resident registration numbers and bank account numbers. It reported to the PIPC on the same day and did not disclose the number affected. [Reported]

## 2. Attack Techniques

- An unidentified outside attacker made unauthorized access to the system and viewed and exfiltrated personal data. The intrusion path and vulnerability have not been disclosed. [Reported] ([Dailysecu (데일리시큐), Counseling platform Trost hacked… even psychiatric treatment history, counselor notes and emotion diaries leaked (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209965))
- Login/authentication tokens and payment agent integration keys were also among the exposed items, so the company invalidated the tokens and revoked the integration keys. [Reported] ([Dailysecu, Counseling platform Trost hacked… even psychiatric treatment history, counselor notes and emotion diaries leaked (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209965))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu original article (designated URL)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Separate sensitive data such as counseling records and treatment history into a separately encrypted store, and limit viewing rights to the parties to the counseling.
- **Cause undisclosed:** Since five days of exfiltration went unnoticed, set real-time alerts on bulk queries and external transfers, and shorten authentication token lifetimes.

## References

- Dailysecu, Counseling platform Trost hacked… even psychiatric treatment history, counselor notes and emotion diaries leaked (2026.12.4): https://www.dailysecu.com/news/articleView.html?idxno=209965

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
