# [Incident Record] Mitri (미트리) (Online Mall Members and Partner Members)

> Summary: Possible leak of members' contact details and addresses, and partner members' resident registration numbers and accounts. An unidentified outsider accessed personal data; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1022-MITRI |
| Target | Mitri (Online Mall Members and Partner Members) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.22 |
| Type | Unauthorized access by an outsider |
| Damage | Possible leak of members' contact details and addresses, and partner members' resident registration numbers and accounts |
| Cause | An unidentified outsider accessed personal data; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 9.28: Mitri confirmed signs that an unidentified outsider had accessed personal data. [Reported]
- 10.22: It posted 'Notice of possible additional personal data leak and apology' on its website, stating that regular members' IDs, names, emails, mobile phone numbers and addresses, and partners' (full members') resident registration numbers and account information are within the possible leak scope. [Reported]
- 10.22: It said members who joined after 2024.5.23 are not considered affected so far, and that the exact affected population and scope are under investigation. The number of victims was not disclosed. [Reported]

## 2. Attack Techniques

- The company disclosed only signs of data access by an outsider; the intrusion path and cause do not appear in the article. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Mitri personal data leak… possible leak even of resident registration numbers and account information (2026.10.29)](https://www.dailysecu.com/news/articleView.html?idxno=209171))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu original article; no links to a company notice or regulator in the article body

## 3. Prevention Checkpoints

- **Cause undisclosed:** Encrypt partner members' resident registration numbers and account numbers with a separate key and narrow view permissions to settlement accounts.
- **Cause undisclosed:** Detect bulk queries and exports of the personal data DB based on access logs, and upon detection immediately determine the affected scope and notify.

## References

- Dailysecu, [Exclusive] Mitri personal data leak… possible leak even of resident registration numbers and account information (2026.10.29): https://www.dailysecu.com/news/articleView.html?idxno=209171

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
