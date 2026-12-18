# [Incident Record] Grubhub (US)

> Summary: Theft of customer support (Zendesk) data confirmed. Reported reuse of secrets leaked in the Drift incident.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0115-GRUBHUB |
| Target | Grubhub (US) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.15 |
| Type | Data leak |
| Damage | Zendesk support and old Salesforce data stolen (reported) |
| Cause | Reuse of secrets and credentials stolen in the Salesloft Drift incident (reported) |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US food delivery platform Grubhub confirmed on January 15 that an outsider had downloaded data from some of its systems [Official]. It was reported that secrets and credentials stolen in the 2025 Salesloft Drift incident were used and that ShinyHunters was demanding money [Reported].

## 2. Attack Techniques

- The company said 'unauthorized individuals recently downloaded data from certain Grubhub systems,' and that financial information and order history were not affected. [Official] ([BleepingComputer, Grubhub confirms hackers stole data in recent security breach (2026.1)](https://www.bleepingcomputer.com/news/security/grubhub-confirms-hackers-stole-data-in-recent-security-breach/))
- Sources said the stolen data was recent data from customer support chat (Zendesk) and old Salesforce data from a February 2025 breach. [Reported] ([BleepingComputer, Grubhub confirms hackers stole data in recent security breach (2026.1)](https://www.bleepingcomputer.com/news/security/grubhub-confirms-hackers-stole-data-in-recent-security-breach/))
- It was reported that secrets and credentials taken in the August 2025 Salesloft Drift OAuth token theft incident were used in the intrusion. [Reported] ([BleepingComputer, Grubhub confirms hackers stole data in recent security breach (2026.1)](https://www.bleepingcomputer.com/news/security/grubhub-confirms-hackers-stole-data-in-recent-security-breach/))
- There are reports that ShinyHunters is demanding bitcoin and negotiating a price for not releasing the data, but the company has not confirmed this. [Reported] ([BleepingComputer, Grubhub confirms hackers stole data in recent security breach (2026.1)](https://www.bleepingcomputer.com/news/security/grubhub-confirms-hackers-stole-data-in-recent-security-breach/))
- The time of the breach and whether customer data was included have not been disclosed. [Reported] ([Security Magazine, Grubhub data stolen in confirmed hack, questions remain (2026.1)](https://www.securitymagazine.com/articles/102081-grubhub-data-stolen-in-confirmed-hack-questions-remain))

## 3. Prevention Checkpoints

- **Integration tokens and secrets:** When an external SaaS integration incident occurs, revoke and reissue all affected OAuth tokens, API keys and passwords at once. (based on inferred path)
- **Support system:** Restrict API access to support tools such as Zendesk by IP and scope and set alerts on bulk exports. (based on inferred path)
- **Data retention:** Set a retention period for support records and delete old data.

## References

- BleepingComputer, Grubhub confirms hackers stole data in recent security breach (2026.1): https://www.bleepingcomputer.com/news/security/grubhub-confirms-hackers-stole-data-in-recent-security-breach/
- Security Magazine, Grubhub data stolen in confirmed hack, questions remain (2026.1): https://www.securitymagazine.com/articles/102081-grubhub-data-stolen-in-confirmed-hack-questions-remain

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
