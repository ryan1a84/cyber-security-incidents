# [Incident Record] Mathspace (Australia)

> Summary: A math learning platform was breached through an unpatched in-house BI tool (Metabase), leaking data of 1.07 million people. Intrusion came three days after the urgent advisory.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0905-MATHSPACE |
| Target | Mathspace (Australia) |
| Category | Overseas |
| Occurred | 8.10 |
| Disclosed | 9.5 |
| Type | Data leak |
| Damage | Data of 1.07 million students, teachers and parents in Australia and New Zealand leaked |
| Cause | SQL injection (CVE-2026-72898) in an unpatched self-hosted Metabase |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Mathspace is an online math learning platform used by schools in Australia, New Zealand, the US and the UK. It announced the breach on its blog around September 5, and 1,079,819 students, staff and parents in Australia and New Zealand were affected [Official].

## 2. Attack Techniques

- The company said a vulnerability in its self-hosted Metabase (internal reporting tool) let the attacker obtain admin privileges without a legitimate login. [Official] ([BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9)](https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/))
- Metabase urged self-hosted customers to upgrade immediately on August 7, but the company's process did not pick up the advisory and it updated only on August 29. [Official] ([iTnews, Late patching of Metabase SQLi bug claims Sydney's Mathspace (2026.9)](https://www.itnews.com.au/news/late-patching-of-metabase-sqli-bug-claims-sydneys-mathspace-628745))
- Press reports identify the flaw as CVE-2026-72898 (CVSS 10.0), a SQL injection that gives administrator access without login. The company's notice does not give a number. [Reported] ([SecurityWeek, Mathspace Data Breach Exposes Over 1 Million People (2026.9)](https://securityweek.com/mathspace-data-breach-exposes-over-1-million-people), [iTnews, Late patching of Metabase SQLi bug claims Sydney's Mathspace (2026.9)](https://www.itnews.com.au/news/late-patching-of-metabase-sqli-bug-claims-sydneys-mathspace-628745))
- The attacker entered the system on August 10 and downloaded data from the Australian reporting DB on August 27; the company confirmed the unauthorized access on September 3. [Official] ([BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9)](https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/))
- It said grades, learning records, password hashes, authentication tokens, and SSO and API credentials were not leaked. [Official] ([BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9)](https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/))
- Around the same time, logistics company ShipMonk also gave notice that it was breached via a Metabase vulnerability. [Reported] ([BleepingComputer, Trezor data breach impact now reaches 81,000 customers (2026.9)](https://www.bleepingcomputer.com/news/security/trezor-data-breach-impact-now-reaches-81-000-customers/))

## 3. Prevention Checkpoints

- **Internal BI tools:** Do not expose reporting tools such as Metabase to the internet; put them behind VPN/SSO, and patch the same day when an urgent security advisory is issued.
- **Reporting DB connections:** Instead of full read access to the production DB, open only the needed views to BI tools.
- **Bulk extraction detection:** Raise an alert when unusual bulk exports go out from BI tools.

## References

- BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9.7): https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/
- BleepingComputer, Trezor data breach impact now reaches 81,000 customers (2026.9.7): https://www.bleepingcomputer.com/news/security/trezor-data-breach-impact-now-reaches-81-000-customers/
- Privacy Guides, Data Breach Roundup (Sep 4 - 10, 2026) (2026.9.11): https://www.privacyguides.org/news/2026/09/11/data-breach-roundup-sep-4-10-2026/
- SecurityWeek, Mathspace Data Breach Exposes Over 1 Million People (2026.9): https://securityweek.com/mathspace-data-breach-exposes-over-1-million-people
- iTnews, Late patching of Metabase SQLi bug claims Sydney's Mathspace (2026.9): https://www.itnews.com.au/news/late-patching-of-metabase-sqli-bug-claims-sydneys-mathspace-628745

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
