# [Incident Record] Foxit (PDF software, Admin Console, USA)

> Summary: Customer integration settings, SAML credentials and Entra client secrets taken; sign-ins tried at 100 tenants. Missing cross-tenant authorization check in the Admin Console.

| Field | Value |
|---|---|
| Incident ID | INC-2027-0101-FOXIT-ADMIN-CONSOLE |
| Target | Foxit (PDF software, Admin Console, USA) |
| Category | Overseas |
| Occurred | 2026.11.24–2026.12.31 |
| Disclosed | 1.1 |
| Type | Vulnerability exploitation |
| Damage | Customer integration settings, SAML credentials and Entra client secrets taken; sign-ins tried at 100 tenants |
| Cause | Missing cross-tenant authorization check in the Admin Console |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 2026.11.24: The first trace, apparently reconnaissance, was left. [Official]
- 2026.12.29 14:52 Pacific: Unusual activity was detected in the console. An emergency fix followed the next day. [Official]
- 2026.12.31 07:18–07:34 UTC: One IP signed in 591 times across 100 tenants with stolen secrets. [Reported]
- The notice came out on the morning of 2027.1.1 Korean time. The number of affected customers is undisclosed. [Official]

## 2. Attack Techniques

- Attackers used a cross-tenant authorization flaw to read other customers' settings and credentials. No CVE is assigned. [Official] ([Foxit, Notice of Coordinated Cyberattack Affecting Foxit Systems (2026.12.31)](https://lifestyle.capitolhilltimes.com/story/1090512/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems/))
- They tested each secret with a Graph token, then requested tokens for Key Vault, Storage and Exchange Online. [Reported] ([The Hacker News, Foxit Confirms Admin Console Breach (2027.1.1)](https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html))
- The fix does not invalidate secrets already issued. [Official] ([Foxit, Notice of Coordinated Cyberattack Affecting Foxit Systems (2026.12.31)](https://lifestyle.capitolhilltimes.com/story/1090512/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems/))
- Where we looked: the Foxit notice, The Hacker News, HOL.

## 3. Prevention Checkpoints

- **Foxit users:** Delete the Foxit directory-sync secret in Entra and check service principal sign-ins for 12.31.
- **Third-party apps:** Give vendor apps read-only rights, use certificates instead of secrets, and restrict source IPs.

## References

- Foxit, Notice of Coordinated Cyberattack Affecting Foxit Systems (2026.12.31): https://lifestyle.capitolhilltimes.com/story/1090512/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems/
- The Hacker News, Foxit Confirms Admin Console Breach (2027.1.1): https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html
- HOL, Foxit Admin Console Entra secrets (2027.1.1): https://hol.org/blog/foxit-admin-console-entra-secrets

---
Source: Security Incident Records, 2027
