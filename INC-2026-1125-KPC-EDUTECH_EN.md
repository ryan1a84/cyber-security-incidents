# [Incident Record] Korea Productivity Center (한국생산성본부) (Edutech Center online training site)

> Summary: Possible leak of members' names, contact details, dates of birth and addresses; scale undisclosed. Malicious file uploaded via an attachment function vulnerability, then DB attacked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1125-KPC-EDUTECH |
| Target | Korea Productivity Center (Edutech Center online training site) |
| Category | Domestic |
| Occurred | 11.22 |
| Disclosed | 11.25 |
| Type | Web vulnerability (file upload) |
| Damage | Possible leak of members' names, contact details, dates of birth and addresses; scale undisclosed |
| Cause | Malicious file uploaded via an attachment function vulnerability, then DB attacked |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.22: The Edutech Center online training site was hit by an external hacking attack, and a possible leak of members' personal data was confirmed. [Reported]
- 11.25: A website notice disclosed the possible leak of names, phone numbers, mobile numbers, dates of birth, gender and addresses, and said the incident had been reported to the PIPC and KISA. Whether data was actually leaked and the scope are under investigation. [Reported]

## 2. Attack Techniques

- The attacker uploaded a malicious file through a security vulnerability in the Edutech Center attachment function to gain entry, then attacked the database from the internal system with SQL injection and the like. [Reported] ([Boannews (보안뉴스), Korea Productivity Center: possible personal data leak... due to hack of its own training site 'Edutech Center' (2026.11.25)](https://www.boannews.com/news/articleView.html?idxno=147537))

## 3. Prevention Checkpoints

- **Attachment function:** Validate uploaded files' extensions and MIME types server-side against an allowlist, and block script execution in the upload path.
- **Detection:** Monitor creation of new executable files in the web root and abnormal bulk queries by DB accounts.
- **Reduce damage:** Minimize the web application's DB account privileges and switch queries to parameter binding.

## References

- Boannews, Korea Productivity Center: possible personal data leak... due to hack of its own training site 'Edutech Center' (2026.11.25): https://www.boannews.com/news/articleView.html?idxno=147537

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
