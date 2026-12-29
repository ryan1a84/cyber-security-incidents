# [Incident Record] Taiwan AI Cloud TWSC (member center, Taiwan)

> Summary: Member center data accessed and overwritten; member count and data types undisclosed. External attack on the member center; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-TWSC-MEMBER-CENTER |
| Target | Taiwan AI Cloud TWSC (member center, Taiwan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.17 |
| Type | Unauthorized access |
| Damage | Member center data accessed and overwritten; member count and data types undisclosed |
| Cause | External attack on the member center; method undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- Evening of 12.17: the company disclosed in a regulatory filing that an attack on its member center overwrote data. [Reported]
- It blocked the attack, serviced the system and notified affected users. It said there was no sign of wider spread. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([iThome, Tatung, Hotai, KHAM and TWSC disclose security incidents (2026.12.18)](https://www.ithome.com.tw/news/181460))
- The overwritten data suggests the attacker gained write access. [Inferred] ([iThome, Tatung, Hotai, KHAM and TWSC disclose security incidents (2026.12.18)](https://www.ithome.com.tw/news/181460))
- Where we looked: iThome (citing the company’s filing). The filing itself was not read.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking authorization on functions that change member data.
- **Bulk changes:** Stop and alert when member data changes in bulk within a short time.

## References

- iThome, Tatung, Hotai, KHAM and TWSC disclose security incidents (2026.12.18): https://www.ithome.com.tw/news/181460

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
