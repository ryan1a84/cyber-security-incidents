# [Incident Record] Énergir (natural gas utility, Quebec, Canada)

> Summary: Contact, usage and billing data of about 100,000 accounts exposed. Unauthorized access via online customer portals, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-ENERGIR |
| Target | Énergir (natural gas utility, Quebec, Canada) |
| Category | Overseas |
| Occurred | 12.3 detected |
| Disclosed | 12.17 |
| Type | Data leak |
| Damage | Contact, usage and billing data of about 100,000 accounts exposed |
| Cause | Unauthorized access via online customer portals, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Quebec gas utility Énergir announced on December 17 that data on about 100,000 residential and business accounts was exposed. It had found suspicious activity in its online portals on December 3 and closed them. [Reported]
- Data includes names, addresses, emails, phone numbers, contract numbers, gas usage and amounts billed and paid. Passwords and sensitive banking data were not compromised, it said. [Reported]
- The customer portal is back with limited features, and the company warned of phishing, impersonation and diverted payments. [Reported]

## 2. Attack Techniques

- Intruders reached customer accounts through online portals including the customer space and had access for about two hours. [Reported] ([CybersecurityNews.ca, Énergir says intruders reached personal data on 100,000 Quebec gas customer accounts (2026.12)](https://cybersecuritynews.ca/news/energir-says-intruders-reached-personal-data-100000-quebec-gas-customer-accounts))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([La Presse Canadienne(Noovo Info), Cyberattaque: environ 100 000 clients d'Énergir touchés (2026.12)](https://www.noovo.info/nouvelles/societe/article/cyberattaque-environ-100-000-clients-denergir-touches/))
- Where we looked: La Presse Canadienne(Noovo Info), CybersecurityNews.ca.

## 3. Prevention Checkpoints

- **Block bulk lookups:** Automatically block bursts of account lookups in the customer portal and check authorization on every record.
- **Cause undisclosed:** Until the method is confirmed, reopen only portal functions that have passed authentication and authorization checks.

## References

- La Presse Canadienne(Noovo Info), Cyberattaque: environ 100 000 clients d'Énergir touchés (2026.12.17): https://www.noovo.info/nouvelles/societe/article/cyberattaque-environ-100-000-clients-denergir-touches/
- CybersecurityNews.ca, Énergir says intruders reached personal data on 100,000 Quebec gas customer accounts (2026.12.17): https://cybersecuritynews.ca/news/energir-says-intruders-reached-personal-data-100000-quebec-gas-customer-accounts

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
