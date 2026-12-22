# [Incident Record] HD Hyundai Robotics (HD현대로보틱스) (official website members)

> Summary: Up to 10 items including members' names, IDs and encrypted passwords; scale undisclosed. Unauthorized external access to the website; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1123-HD-HYUNDAI-ROBOTICS |
| Target | HD Hyundai Robotics (official website members) |
| Category | Domestic |
| Occurred | 11.19 |
| Disclosed | 11.23 |
| Type | Website hack |
| Damage | Up to 10 items including members' names, IDs and encrypted passwords; scale undisclosed |
| Cause | Unauthorized external access to the website; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.19: The company detected signs of unauthorized external access to website member data. [Reported]
- 11.20: It confirmed the personal data leak, blocked the attacking IPs and isolated the related servers. [Reported]
- 11.23: It announced that up to 10 items, including member type, name, ID, encrypted password, mobile phone number and email, were leaked, and posted an apology. The number of affected people was not disclosed. [Reported]

## 2. Attack Techniques

- The company said only that it was an external attack and did not disclose the intrusion path. It explained it was checking for further abnormal access after blocking the attacking IPs and isolating servers. [Reported] ([iNews24 (아이뉴스24), HD Hyundai Robotics website hacked⋯up to 10 items of member personal data leaked (2026.11.23)](https://inews24.com/view/2029384))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: iNews24; company apology (unconfirmed)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking whether the corporate website member DB is separated from the business network and whether there are web server vulnerabilities or traces of web shells.
- **Cause undisclosed:** Recommend password resets and multi-factor authentication so that B2B customer accounts using the same password are not reused on customer portals or partner systems.

## References

- iNews24, HD Hyundai Robotics website hacked⋯up to 10 items of member personal data leaked (2026.11.23): https://inews24.com/view/2029384

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
