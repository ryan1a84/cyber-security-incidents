# [Incident Record] Felica Pocket Marketing (municipal apps and local currency, Japan)

> Summary: Apps of several municipalities stopped; user and merchant data possibly viewed. Unauthorized access to app services for municipalities, method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-FELICA-POCKET-MARKETING |
| Target | Felica Pocket Marketing (municipal apps and local currency, Japan) |
| Category | Overseas |
| Occurred | Suspended from 12.13 |
| Disclosed | 12.16 |
| Type | Supply chain |
| Damage | Apps of several municipalities stopped; user and merchant data possibly viewed |
| Cause | Unauthorized access to app services for municipalities, method undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The company provides local apps and local currency services to municipalities. It confirmed unauthorized access and began suspending some apps in stages from December 13. [Official]
- Some user and merchant data may have been viewed by a third party. The notice does not give the items, numbers or affected apps. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([Felica Pocket Marketing notice (2026.12)](https://felicapocketmk.co.jp/news/suspend/))
- Where we looked: Felica Pocket Marketing notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Municipalities should list the resident data held in outsourced apps and check it against the vendor's notice.
- **Separate municipalities:** Do not let apps for different areas share servers or admin accounts.
- **Plan for outages:** Prepare paper voucher or card procedures for when app payments stop.

## References

- Felica Pocket Marketing notice (2026.12.16): https://felicapocketmk.co.jp/news/suspend/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
