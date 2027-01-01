# [Incident Record] Amplifon Americas (US)

> Summary: About 1.33 million people (medical, ID and some SSNs). Files exfiltrated after an internal system intrusion; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1106-AMPLIFON-AMERICAS |
| Target | Amplifon Americas (US) |
| Category | Overseas |
| Occurred | 1.18~2.8 (file exfiltration) |
| Disclosed | 11.6 |
| Type | Data leak |
| Damage | About 1.33 million people (medical, ID and some SSNs) |
| Cause | Files exfiltrated after an internal system intrusion; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Hearing aid company Amplifon Americas announced that data on more than 1.33 million people was taken in an intrusion in January–February [Official]. The Texas filing lists 1,332,826 people [Reported].
- Leaked items include ID numbers such as driver's licenses, hearing and medical information, insurance information, and some SSNs and financial information [Official].

## 2. Attack Techniques

- An attacker who broke into internal systems in January copied files from some systems between January 18 and February 8. [Official] ([SecurityWeek, Amplifon Americas Data Breach Impacts 1.3 Million (2026.11)](https://www.securityweek.com/amplifon-americas-data-breach-impacts-1-3-million/))
- The intrusion was contained quickly, but reviewing the leaked files took about 8 months. [Reported] ([SecurityWeek, Amplifon Americas Data Breach Impacts 1.3 Million (2026.11)](https://www.securityweek.com/amplifon-americas-data-breach-impacts-1-3-million/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: SecurityWeek, security media search. [Reported] ([SecurityWeek, Amplifon Americas Data Breach Impacts 1.3 Million (2026.11)](https://www.securityweek.com/amplifon-americas-data-breach-impacts-1-3-million/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review external access paths and accounts for file servers holding medical and ID data.
- **Exfiltration detection:** Set bulk-access alerts on file servers to catch file copying spread over 3 weeks.
- **Notification delay:** Review leaked data in parallel with outside experts to shorten the time to notification.

## References

- SecurityWeek, Amplifon Americas Data Breach Impacts 1.3 Million (2026.11.9): https://www.securityweek.com/amplifon-americas-data-breach-impacts-1-3-million/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
