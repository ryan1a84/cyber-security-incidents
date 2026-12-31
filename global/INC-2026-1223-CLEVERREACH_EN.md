# [Incident Record] CleverReach (newsletter SaaS, Germany)

> Summary: Client accounts, password hashes, DKIM keys, OAuth tokens. Previously unknown flaw gave access to part of the systems.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-CLEVERREACH |
| Target | CleverReach (newsletter SaaS, Germany) |
| Category | Overseas |
| Occurred | 12.22 |
| Disclosed | 12.23 |
| Type | Supply chain |
| Damage | Client accounts, password hashes, DKIM keys, OAuth tokens |
| Cause | Previously unknown flaw gave access to part of the systems |
| Impact Scale | Large |
| Attack Cost | High (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- Outsiders broke into German newsletter service CleverReach in the early hours of Dec 22. It was detected at 06:02 and ended at 06:52. [Official]
- Client usernames, emails, addresses, phones, bcrypt password hashes, DKIM keys and REST API OAuth tokens were affected, plus recipient emails in some cases. Payment data were not. [Official]
- All OAuth tokens were deleted, and clients were told to change passwords, renew DKIM keys and reconnect integrations. [Official]
- 12.30: The City of Bregenz, Austria, said emails of its newsletter subscribers may have leaked. Some recipients got phishing aimed at bank data. The city changed passwords and told the data protection authority. [Reported]

## 2. Attack Techniques

- A previously unknown vulnerability was used for brief access to part of the systems. [Official] ([CleverReach, important information about a security incident (notice) (2026.12)](https://support.cleverreach.com/hc/de/articles/42002378710930))
- With DKIM keys an attacker could forge mail signed for a client's domain. [Inferred] ([CleverReach, important information about a security incident (notice) (2026.12)](https://support.cleverreach.com/hc/de/articles/42002378710930))
- Where we looked: CleverReach notice.

## 3. Prevention Checkpoints

- **Rotate keys and tokens:** Keep an inventory of stored API keys, OAuth tokens and signing keys, and revoke and reissue all of them after a breach.
- **Rotate DKIM:** When a mailing provider is breached, publish new DKIM selectors in DNS at once and remove the old ones.
- **Cut integrations fast:** Define an owner and a procedure to revoke and reissue API keys and linked accounts as soon as a partner is breached.

## References

- CleverReach, important information about a security incident (notice) (2026.12.26): https://support.cleverreach.com/hc/de/articles/42002378710930
- VOL.AT, City of Bregenz hit by cyberattack (2026.12.30): https://www.vol.at/stadt-bregenz-ist-opfer-eines-cyberangriffs/11709875
- Der Standard, City of Bregenz hit by cyberattack (2026.12.30): https://www.derstandard.at/story/3000000356378/stadt-bregenz-opfer-eines-cyberangriffs

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
