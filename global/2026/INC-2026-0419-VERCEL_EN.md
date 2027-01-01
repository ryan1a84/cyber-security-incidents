# [Incident Record] Vercel (USA)

> Summary: Internal systems and some customers' environment variables exposed. Employee account taken over via an external AI tool's OAuth app.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0419-VERCEL |
| Target | Vercel (USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.19 |
| Type | Supply chain |
| Damage | Internal systems and some customers' environment variables exposed |
| Cause | Employee account taken over through a breach of the Context.ai OAuth app |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- When Context.ai, an AI tool used by an employee of frontend cloud Vercel, was breached, the employee's Google Workspace account was taken over through its OAuth app and the attacker got into the internal environment [Official]. Some unencrypted customer environment variables were exposed, requiring customers to rotate secrets [Official].

## 2. Attack Techniques

- Through the breach of AI platform Context.ai, a Vercel employee's Google Workspace account was taken over via that service's Google Workspace OAuth app. [Official] ([BleepingComputer, Vercel confirms breach as hackers claim to be selling stolen data (2026.4.19)](https://www.bleepingcomputer.com/news/security/vercel-confirms-breach-as-hackers-claim-to-be-selling-stolen-data/))
- Using this account, the attacker entered the internal environment and expanded access by enumerating environment variables that were not encrypted at rest because they lacked the 'sensitive' flag. [Official] ([BleepingComputer, Vercel confirms breach as hackers claim to be selling stolen data (2026.4.19)](https://www.bleepingcomputer.com/news/security/vercel-confirms-breach-as-hackers-claim-to-be-selling-stolen-data/))
- Employee information, internal logs and some environment variables were viewed; the company said the most sensitive secrets were not included. [Reported] ([Check Point Research, 27th April – Threat Intelligence Report (2026.4.27)](https://research.checkpoint.com/2026/27th-april-threat-intelligence-report/))
- Vercel published the malicious OAuth app ID and advised customers to review environment variables, use sensitive variable settings and rotate secrets. [Official] ([BleepingComputer, Vercel confirms breach as hackers claim to be selling stolen data (2026.4.19)](https://www.bleepingcomputer.com/news/security/vercel-confirms-breach-as-hackers-claim-to-be-selling-stolen-data/))
- A seller calling themselves ShinyHunters claimed to be selling access keys, source code, and NPM and GitHub tokens, but this was not confirmed. [Claimed] ([BleepingComputer, Vercel confirms breach as hackers claim to be selling stolen data (2026.4.19)](https://www.bleepingcomputer.com/news/security/vercel-confirms-breach-as-hackers-claim-to-be-selling-stolen-data/))

## 3. Prevention Checkpoints

- **Third-party OAuth apps:** Allow external AI tool OAuth apps connecting to Google Workspace only via an allowlist and reduce their permission scopes.
- **Deployment environment variables:** Keep all API keys and tokens in encrypted storage (sensitive variables), and rotate them immediately if exposed.
- **Account anomalies:** Detect bulk queries of internal consoles and environment variables by employee accounts.

## References

- BleepingComputer, Vercel confirms breach as hackers claim to be selling stolen data (2026.4.19): https://www.bleepingcomputer.com/news/security/vercel-confirms-breach-as-hackers-claim-to-be-selling-stolen-data/
- Check Point Research, 27th April – Threat Intelligence Report (2026.4.27): https://research.checkpoint.com/2026/27th-april-threat-intelligence-report/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
