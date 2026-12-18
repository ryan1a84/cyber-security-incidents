# [Incident Record] ARTEX AI intrusion campaign (multiple countries)

> Summary: Governments, finance and infrastructure in many countries; admin privileges in under 3 hours in some cases. Chained password spraying, exposed credentials and misconfigurations.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1113-ARTEX-FBI |
| Target | ARTEX AI intrusion campaign (multiple countries) |
| Category | Overseas |
| Occurred | 2026.10– (per FBI) |
| Disclosed | 11.13 |
| Type | Intrusion campaign |
| Damage | Governments, finance and infrastructure in many countries; admin privileges in under 3 hours in some cases |
| Cause | Chained password spraying, exposed credentials and misconfigurations |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The FBI warned of ARTEX-based attacks in a FLASH alert on Friday, November 13, and issued an additional Public Service Announcement (PSA) on December 5 [Official].
- Since October 2026 it has targeted organizations in many countries in government, law enforcement, finance, technology, defense, healthcare and other sectors, and in some cases it took less than 3 hours from the first attack to admin privileges [Reported].
- The ConnectWise Cloud Backup supply chain attack and attacks on Korean banks were cited as examples. Korean victims are recorded separately in the domestic records [Reported].

## 2. Attack Techniques

- It used password spraying and credential validation through proxy infrastructure. [Official] ([FBI IC3, Public Service Announcement I-120526-PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- It used newly found or exposed credentials and tested ADFS, Azure AD and Exchange logins with Playwright. [Official] ([FBI IC3, Public Service Announcement I-120526-PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- It found APIs and subdomains through certificate transparency logs, and chained small misconfigurations to obtain admin privileges. [Official] ([FBI IC3, Public Service Announcement I-120526-PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- It hijacked non-human accounts such as service accounts and API tokens and abused cloud app permissions. [Official] ([FBI IC3, Public Service Announcement I-120526-PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- It targeted less-attended systems such as partner portals, employee apps, legacy services and external integrations. [Reported] ([BleepingComputer, FBI warns ARTEX AI hacking tool is powering global cyberattacks (2026.11.15)](https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/))
- Traces such as "artex-auth-pentest" may remain in the User-Agent, but it can be changed after reconnaissance. [Official] ([BleepingComputer, FBI urges automated defenses against AI-powered cyberattacks (2026.12.6)](https://bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks))

## 3. Prevention Checkpoints

- **Login exposure:** Reduce external exposure of admin pages and ADFS/Exchange logins, and put password spraying detection in place.
- **Non-human accounts:** Replace service account and app secrets with short-lived tokens and monitor service principal logins.
- **Automated blocking:** Automate credential revocation and system isolation to match attacks faster than humans.

## References

- BleepingComputer, FBI warns ARTEX AI hacking tool is powering global cyberattacks (2026.11.15): https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/
- FBI IC3, Public Service Announcement I-120526-PSA (2026.12.5): https://www.ic3.gov/PSA/2026/PSA261205
- BleepingComputer, FBI urges automated defenses against AI-powered cyberattacks (2026.12.6): https://bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
