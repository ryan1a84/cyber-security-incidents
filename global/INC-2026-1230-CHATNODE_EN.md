# [Incident Record] ChatNode (AI chatbot builder, USA)

> Summary: Customer database, uploaded files, chats and API keys copied; service closed; number undisclosed. Unauthorized access to the database and storage; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1230-CHATNODE |
| Target | ChatNode (AI chatbot builder, USA) |
| Category | Overseas |
| Occurred | 12.6–12.22 |
| Disclosed | 12.30 |
| Type | Data leak |
| Damage | Customer database, uploaded files, chats and API keys copied; service closed; number undisclosed |
| Cause | Unauthorized access to the database and storage; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.6–12.22: Outsiders downloaded files from its servers. The database was copied on 12.20–12.21. [Reported]
- 12.23: All users were logged out and passwords reset. [Reported]
- 12.29: It shut down, citing persistent security risks. On 12.30 it reported the breach to Vermont. [Reported]
- In mid-December its website claimed more than 3,500 client companies. [Reported]

## 2. Attack Techniques

- The entry method is undisclosed. Customer AI keys, Slack tokens and the company's payment keys may also be exposed. [Reported] ([FrenchBreaches, ChatNode shuts down its services (2026.12.31)](https://frenchbreaches.com/en/blog/chatnode-ai-hack-theft-conversations-data-shutdown))
- Where we looked: FrenchBreaches, CyberSIXT. The company statement could not be read because its site is closed.

## 3. Prevention Checkpoints

- **Client companies:** Revoke API keys and Slack tokens stored in ChatNode and remove its chatbot code from your site.
- **AI chatbots:** Track internal documents fed to chatbots and keep personal data out.
- **Key storage:** Encrypt customer keys in a key management service separate from the database.

## References

- FrenchBreaches, ChatNode shuts down its services (2026.12.31): https://frenchbreaches.com/en/blog/chatnode-ai-hack-theft-conversations-data-shutdown
- CyberSIXT, ChatNode shuts down after hack (2026.12.31): https://cybersixt.com/originals/chatnode-shut-down-breach

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
