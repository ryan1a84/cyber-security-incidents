# [Incident Record] Ivanti (cloud ITSM service, USA)

> Summary: Customer integration credentials stolen, customer Microsoft 365 accessed, service suspended. Integration credential DB accessed, app secrets reused at customers; first entry undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-IVANTI-ITSM-CLOUD |
| Target | Ivanti (cloud ITSM service, USA) |
| Category | Overseas |
| Occurred | 12.17 detected |
| Disclosed | 12.21 |
| Type | Data leak |
| Damage | Customer integration credentials stolen, customer Microsoft 365 accessed, service suspended |
| Cause | Integration credential DB accessed, app secrets reused at customers; first entry undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Ivanti detected suspicious activity in one cloud ITSM environment on December 17, saw it in more environments on December 20, and suspended its commercial ITSM cloud on December 21. [Reported]
- The attacker accessed a database of credentials customers supplied for mail, login and business system integrations. Hundreds of customers reported attempted use; the number actually accessed is undisclosed. [Reported]
- Ivanti told all commercial ITSM customers to treat shared credentials as compromised and rotate them. Thirteen environments were still down on December 23. [Reported]

## 2. Attack Techniques

- Stolen application client secrets were used to sign in directly to customer Microsoft 365 tenants. No user sign-in was involved, so no MFA prompt appeared. [Reported] ([Help Net Security, AI-driven attack forces Ivanti to shut down its cloud ITSM platform (2026.12)](https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/))
- The attacker enumerated users and admin roles through Microsoft Graph and searched mailboxes for words such as password, secret and VPN before pulling messages. [Reported] ([Help Net Security, AI-driven attack forces Ivanti to shut down its cloud ITSM platform (2026.12)](https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/))
- New secrets and certificates were added to other applications, leaving access that survives rotation of the original credential. [Reported] ([The Hacker News, Hackers Behind Ivanti Breach Signed In to Microsoft Tenants Using App Secrets They Created (2026.12)](https://thehackernews.com/2026/12/hackers-behind-ivanti-breach-signed-in.html))
- Ivanti described an automated attack using AI tooling, including ARTEX, and does not believe a zero-day was used. How the database was first reached is undisclosed. [Reported] ([Help Net Security, AI-driven attack forces Ivanti to shut down its cloud ITSM platform (2026.12)](https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/))
- Where we looked: Help Net Security, The Hacker News, Ivanti notice (body did not load).

## 3. Prevention Checkpoints

- **Rotate integration credentials:** Rotate every mail, SSO and business system credential stored in the ITSM platform and revoke the old values.
- **Review added secrets:** Check Entra ID applications for secrets, certificates, owners and permissions added since December 17 and remove any you did not approve.
- **Least privilege for apps:** Limit integration apps to the mailboxes they need instead of tenant-wide mail access, and restrict source IPs.

## References

- Help Net Security, AI-driven attack forces Ivanti to shut down its cloud ITSM platform (2026.12.23): https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/
- The Hacker News, Hackers Behind Ivanti Breach Signed In to Microsoft Tenants Using App Secrets They Created (2026.12.23): https://thehackernews.com/2026/12/hackers-behind-ivanti-breach-signed-in.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
