# [Incident Record] Logz.io (log analytics SaaS, USA/Israel)

> Summary: Customer log data accessed; cloud and AI keys inside logs at risk. Stolen API tokens used to search customer logs; how they were stolen is undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-LOGZ-IO |
| Target | Logz.io (log analytics SaaS, USA/Israel) |
| Category | Overseas |
| Occurred | 12.21 detected |
| Disclosed | 12.21 |
| Type | Data leak |
| Damage | Customer log data accessed; cloud and AI keys inside logs at risk |
| Cause | Stolen API tokens used to search customer logs; how they were stolen is undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 21 Logz.io found that an attacker had stolen API tokens and reached restricted networks, and it removed all current API tokens. [Official]
- The attacker had access to customer data, and the company told customers to assume that data sent to Logz.io was accessed. The number of customers is undisclosed. [Official]
- It advised rotating every secret that may appear in logs and began providing account-level findings in the app from December 24. [Official]

## 2. Attack Techniques

- Stolen API tokens were used to search customer logs. [Official] ([Logz.io, status page security incident updates (2026.12)](https://status.logz.io/))
- Searches targeted Google Cloud service account keys, private keys, Vertex AI and Gemini credentials, access tokens and AI agent (MCP) configuration. [Official] ([Logz.io, status page security incident updates (2026.12)](https://status.logz.io/))
- How the API tokens were stolen is undisclosed. [Official] ([Logz.io, status page security incident updates (2026.12)](https://status.logz.io/))
- Where we looked: Logz.io status page.

## 3. Prevention Checkpoints

- **Strip secrets from logs:** Mask keys, tokens and passwords in applications and collectors before sending logs to an outside service.
- **Restrict tokens:** Limit log service API tokens by source IP and scope, and set an expiry.
- **Rotate exposed keys:** Find cloud and AI service keys that ever appeared in logs, rotate them and check for unusual use.

## References

- Logz.io, status page security incident updates (2026.12.21): https://status.logz.io/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
