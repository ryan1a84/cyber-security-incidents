# [Incident Record] Ministry of the Interior and Safety (행정안전부) (government work email system)

> Summary: Abnormal access to about 300 work email accounts; personal data in emails. Via local government networks, exploiting a single sign-on (SSO) vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-MOIS-WORKMAIL |
| Target | Ministry of the Interior and Safety (행정안전부) (government work email system) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.16 |
| Type | Exploitation of single sign-on (SSO) vulnerability |
| Damage | Abnormal access to about 300 work email accounts; personal data in emails |
| Cause | Via local government networks, exploiting a single sign-on (SSO) vulnerability |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.9: The Ministry of the Interior and Safety was notified by a related agency that the work email system had been hacked. [Reported]
- 11.16: The government announced the start of a joint inspection by related agencies. About 300 accounts showed abnormal access; since this is the number of accounts with access logs, it may differ from the actual scope of viewing and leakage. [Reported]
- 11.27: The Ministry of Foreign Affairs, in a caution notice on its website, described the leaked information as 'personal data included in email contents'. [Reported]
- 11.29: The Ministry of the Interior and Safety said it notified the affected individuals but did not disclose whether external petitioners were included or how they were notified. It plans to identify the cause and announce measures by year-end. [Reported]

## 2. Attack Techniques

- The attacker was found to have accessed the work email system via some local government networks. [Reported] ([Dailysecu (데일리시큐), Ministry of the Interior's work email hacked in about 300 accounts…were petitioners notified of the leak too? (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209825))
- A vulnerability in the single sign-on (SSO) function, which lets users log in to multiple work services at once, was found to have been exploited. [Reported] ([Dailysecu, Ministry of the Interior's work email hacked in about 300 accounts…were petitioners notified of the leak too? (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209825))
- The hack became known not through the ministry's own detection but through a related agency's notification (11.9). [Reported] ([Dailysecu, Ministry of the Interior's work email hacked in about 300 accounts…were petitioners notified of the leak too? (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209825))

## 3. Prevention Checkpoints

- **Single sign-on (SSO):** Review and patch vulnerabilities at work email SSO integration points, and separately verify authentication requests coming from local government networks.
- **Detection:** Treat mail account access from unusual networks or times, and bulk viewing, as anomalies and cut them off immediately.
- **Damage reduction:** Shorten retention for petitioner personal data left in email bodies and attachments and delete it periodically.

## References

- Dailysecu, Ministry of the Interior's work email hacked in about 300 accounts…were petitioners notified of the leak too? (2026.11.29): https://www.dailysecu.com/news/articleView.html?idxno=209825

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
