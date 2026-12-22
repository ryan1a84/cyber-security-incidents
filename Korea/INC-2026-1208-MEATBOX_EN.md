# [Incident Record] Meatbox Global (미트박스글로벌) (Meatbox)

> Summary: Part of customers' names, contact numbers, addresses, etc.; scale undisclosed. An outsider accessed internal systems without authorization; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1208-MEATBOX |
| Target | Meatbox Global (Meatbox) |
| Category | Domestic |
| Occurred | 12.4 |
| Disclosed | 12.8 |
| Type | Unauthorized external access |
| Damage | Part of customers' names, contact numbers, addresses, etc.; scale undisclosed |
| Cause | An outsider accessed internal systems without authorization; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.4: At around 8:45 a.m., an outsider first accessed internal systems without authorization. [Reported]
- 12.8: The company posted a personal data leak notice on its website. Some of mobile number, member ID, email, name and address were leaked per customer, and the total number of people was not disclosed. [Official]
- 12.8: It blocked the intrusion IP, reported to KISA and the Personal Information Protection Commission (PIPC), and advised members to change their passwords. [Official]

## 2. Attack Techniques

- The company stated that an outsider accessed internal systems without authorization, and it blocked the IP used for the intrusion. The exploited vulnerability and dwell time were not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] KOSDAQ-listed Meatbox Global hacked… customer names, addresses, mobile numbers and other personal data leaked (2026.12.9)](https://www.dailysecu.com/news/articleView.html?idxno=210087))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; Meatbox notice (as quoted in the article)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Since the access path was not disclosed, start by checking whether externally exposed admin screens and APIs require authentication, and their access logs.
- **Catch it earlier:** Given the gap between the first access (12.4) and the notice (12.8), it is advisable to set up anomaly detection alerts for bulk queries of member information.

## References

- Dailysecu, [Exclusive] KOSDAQ-listed Meatbox Global hacked… customer names, addresses, mobile numbers and other personal data leaked (2026.12.9): https://www.dailysecu.com/news/articleView.html?idxno=210087

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
