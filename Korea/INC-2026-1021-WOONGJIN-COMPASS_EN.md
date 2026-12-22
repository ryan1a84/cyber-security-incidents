# [Incident Record] Woongjin Compass (웅진컴퍼스) (Discovery of Play (놀이의발견))

> Summary: Nicknames, mobile phone numbers and emails of about 67,000 members. Unauthorized external access to the admin system (back office), path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1021-WOONGJIN-COMPASS |
| Target | Woongjin Compass (Discovery of Play) |
| Category | Domestic |
| Occurred | 10.18 |
| Disclosed | 10.21 |
| Type | Unauthorized access to admin system |
| Damage | Nicknames, mobile phone numbers and emails of about 67,000 members |
| Cause | Unauthorized external access to the admin system (back office), path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.18: There was unauthorized access to the admin system on October 18–19, and nicknames, mobile phone numbers and emails of about 67,000 members were leaked. Passwords and payment information were not included. [Reported]
- 10.21: The company blocked the access path and notified users (disclosure date based on the Boannews (보안뉴스) report cited in the lead; original not confirmed). [Reported]
- 11.2: Digital Daily (디지털데일리) reported it again as a leak case in the education industry. [Reported]

## 2. Attack Techniques

- An outsider accessed the admin system without authorization and queried member information; the intrusion method was not disclosed. [Reported] ([Digital Daily, 'From academies and publishing to experiences'… red light for personal data in the education industry (2026.11.2)](https://m.ddaily.co.kr/page/view/2026110210284203060))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Digital Daily; Boannews search (original not found)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Hide the admin system behind the internal network/VPN and mandate source IP restrictions and two-factor authentication.
- **Cause undisclosed:** Log bulk member queries and downloads by admin accounts and raise alerts at anomalous times.

## References

- Digital Daily, 'From academies and publishing to experiences'… red light for personal data in the education industry (2026.11.2): https://m.ddaily.co.kr/page/view/2026110210284203060

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
