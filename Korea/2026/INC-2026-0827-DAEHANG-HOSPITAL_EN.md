# [Incident Record] Daehang Hospital (대항병원) (website)

> Summary: Members' names, IDs, contacts and online consultation records; number of people undisclosed. Outsider accessed customer data on the website without authorization (path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0827-DAEHANG-HOSPITAL |
| Target | Daehang Hospital (대항병원) (website) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 8.27 |
| Type | Web intrusion |
| Damage | Members' names, IDs, contacts and online consultation records; number of people undisclosed |
| Cause | Outsider accessed customer data on the website without authorization (path undisclosed) |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 8.14: The hospital was reported to have confirmed signs of a leak of website member information. [Reported]
- 8.27: A report said the hospital announced that an external third party accessed customer data on the website without authorization, leaking name, ID, date of birth, mobile phone, email, online consultation requests and inquiry records. The number of people was not disclosed. [Reported]
- 8.27: The hospital said it reported to the relevant authorities and took emergency measures. [Reported]

## 2. Attack Techniques

- An external third party accessed customer data on the hospital website without authorization; the specific intrusion path was not disclosed. [Reported] ([Dailymedi (데일리메디), Colorectal specialist Daehang Hospital hacked… patient personal data leaked (2026.8.27)](https://www.dailymedi.com/news/news_view.php?wr_id=939848))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailymedi; web search (Nocut News original not found)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review access paths to the website member and consultation DB (admin pages, board/consultation form vulnerabilities) and block externally exposed admin functions. (based on inferred path)
- **Cause undisclosed:** Shorten the retention period for sensitive data such as consultation records and separate it from the web DB to reduce the scope of a leak.

## References

- Dailymedi, Colorectal specialist Daehang Hospital hacked… patient personal data leaked (2026.8.27): https://www.dailymedi.com/news/news_view.php?wr_id=939848

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
