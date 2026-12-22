# [Incident Record] Korea Invention Promotion Association (IDEARO platform)

> Summary: About 62MB transferred out; whether personal data leaked is unconfirmed. Server breached and malicious program executed via a file upload function vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1114-KIPA-IDEARO |
| Target | Korea Invention Promotion Association (한국발명진흥회) (IDEARO (아이디어로) platform) |
| Category | Domestic |
| Occurred | 11.6 |
| Disclosed | 11.14 |
| Type | File upload vulnerability / malware installation |
| Damage | About 62MB transferred out; whether personal data leaked is unconfirmed |
| Cause | Server breached and malicious program executed via a file upload function vulnerability |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.6: Illegal access exploiting a vulnerability in the IDEARO platform's file upload function began and continued until the 11th. [Reported]
- 11.11: The breach was confirmed and the server was cut off; it was confirmed that about 62MB of data had been transferred out. [Reported]
- 11.14: A 'Notice on possible personal data leak' was posted. It said project participation attachments may have contained names, ages, sexes, phone numbers, emails and addresses, but no actual leak was confirmed, and there were no traces of intrusion on the member data server, which is stored separately and encrypted. [Official]
- 11.15: Dailysecu reported how the malicious program was installed and data transferred out. The malware type, privilege level and exact vulnerability were not disclosed. [Reported]

## 2. Attack Techniques

- The attacker exploited a vulnerability in the platform's file upload function to reach a server behind the firewall. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Korea Invention Promotion Association 'IDEARO' platform hacked… 62MB of data leaked after malware installed (2026.11.15)](https://www.dailysecu.com/news/articleView.html?idxno=209524))
- A malicious program was installed and executed on the server, and the user attachment storage was also accessible. Because the communication was encrypted, whether attachments were viewed or copied has not been confirmed. [Reported] ([Dailysecu, [Exclusive] Korea Invention Promotion Association 'IDEARO' platform hacked… 62MB of data leaked after malware installed (2026.11.15)](https://www.dailysecu.com/news/articleView.html?idxno=209524))
- The agency said it cut off the server, separated the attachment storage, removed the malicious program and fixed the vulnerability. [Reported] ([Dailysecu, [Exclusive] Korea Invention Promotion Association 'IDEARO' platform hacked… 62MB of data leaked after malware installed (2026.11.15)](https://www.dailysecu.com/news/articleView.html?idxno=209524))

## 3. Prevention Checkpoints

- **File upload function:** Block web shell and malware uploads by validating uploaded file extensions and content and separating them into a non-executable storage path.
- **Server monitoring:** Detect new executables and external encrypted traffic on web servers to catch access that went on for 5 days earlier.
- **Attachment storage:** Separate attachment storage from the web server and delete attachments containing personal data once their retention period expires.

## References

- Dailysecu, [Exclusive] Korea Invention Promotion Association 'IDEARO' platform hacked… 62MB of data leaked after malware installed (2026.11.15): https://www.dailysecu.com/news/articleView.html?idxno=209524

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
