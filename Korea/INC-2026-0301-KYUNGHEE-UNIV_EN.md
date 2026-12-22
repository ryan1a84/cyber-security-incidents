# [Incident Record] Kyung Hee University (경희대학교) (Portal Info21)

> Summary: Names, student IDs, addresses, contact details, etc. of 89 students. Portal login with externally leaked credentials; 89 accounts succeeded.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0301-KYUNGHEE-UNIV |
| Target | Kyung Hee University (Portal Info21) |
| Category | Domestic |
| Occurred | 2.12 |
| Disclosed | 3.1 |
| Type | Credential stuffing |
| Damage | Names, student IDs, addresses, contact details, etc. of 89 students |
| Cause | Portal login with externally leaked credentials; 89 accounts succeeded |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 2.12: 373 login attempts were made to Info21 from 5 overseas IPs, including Malaysia, and 89 accounts were compromised. [Reported]
- 2.12: Detected at around 2:35 p.m. via a student report; the overseas IPs were blocked and the passwords of affected accounts were reset. [Reported]
- 3.1: It was reported that basic information (name, photo, student ID, department, academic status) of 56 people and detailed information including address, phone number and email of 33 people were exposed, and that the incident was reported to the Ministry of Education Cyber Safety Center and the Personal Information Protection Portal. Second-factor authentication for external network access was extended to students. [Reported]

## 2. Attack Techniques

- It was a credential stuffing attack using credentials collected from the dark web and elsewhere. [Reported] ([The University Press (대학주보), Info21 hacking occurs… information of 89 people leaked (2026.3.1)](https://media.khu.ac.kr/bbs/board.php?bo_table=univJubo&wr_id=38644))
- 373 attempts from 5 overseas IPs, including a Malaysian IP, succeeded in logging in to 89 accounts. [Reported] ([The University Press, Info21 hacking occurs… information of 89 people leaked (2026.3.1)](https://media.khu.ac.kr/bbs/board.php?bo_table=univJubo&wr_id=38644))
- At the time, second-factor authentication for external network access applied only to faculty and staff, and the school first learned of the incident from a student report, not its own detection. [Reported] ([The University Press, Info21 hacking occurs… information of 89 people leaked (2026.3.1)](https://media.khu.ac.kr/bbs/board.php?bo_table=univJubo&wr_id=38644))

## 3. Prevention Checkpoints

- **Portal login:** Apply second-factor authentication to everyone accessing from external networks, and limit login failures per IP and per account.
- **Detection:** Raise real-time alerts on login attempts from overseas IPs that span multiple accounts.
- **Reducing damage:** Mask addresses and contact details on portal screens by default, and proactively reset accounts with reused passwords by checking against leaked credential lists.

## References

- The University Press, Info21 hacking occurs… information of 89 people leaked (2026.3.1): https://media.khu.ac.kr/bbs/board.php?bo_table=univJubo&wr_id=38644

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
