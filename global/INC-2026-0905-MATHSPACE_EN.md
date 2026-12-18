# [Incident Record] Mathspace (Australia)

> Summary: A math learning platform's in-house BI tool (Metabase) was breached without login, leaking data of 1.07 million people. Overlaps with a contemporaneous wave of Metabase attacks.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0905-MATHSPACE |
| Target | Mathspace (Australia) |
| Category | Overseas |
| Occurred | 8.10 |
| Disclosed | 9.5 |
| Type | Data leak |
| Damage | Data of 1.07 million students, teachers and parents in Australia and New Zealand leaked |
| Cause | Admin privileges obtained via a vulnerability in self-hosted Metabase |
| Impact Scale | Large |
| Attack Cost | High (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Mathspace is an online math learning platform used by schools in Australia, New Zealand, the US and the UK. It announced the breach on its blog around September 5, and 1,079,819 students, staff and parents in Australia and New Zealand were affected [Official].

## 2. Attack Techniques

- The company said a vulnerability in its self-hosted Metabase (internal reporting tool) let the attacker obtain admin privileges without a legitimate login. [Official] ([BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9)](https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/))
- The attacker entered the system on August 10 and downloaded data from the Australian reporting DB on August 27; the company confirmed the unauthorized access on September 3. [Official] ([BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9)](https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/))
- It said grades, learning records, password hashes, authentication tokens, and SSO and API credentials were not leaked. [Official] ([BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9)](https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/))
- At the same time there was an attack wave using a Metabase SQL injection zero-day, and logistics company ShipMonk also gave notice that it was breached via a Metabase vulnerability, but whether it is the same flaw was not confirmed. [Reported] ([BleepingComputer, Trezor data breach impact now reaches 81,000 customers (2026.9)](https://www.bleepingcomputer.com/news/security/trezor-data-breach-impact-now-reaches-81-000-customers/))

## 3. Prevention Checkpoints

- **Internal BI tools:** Do not expose reporting tools such as Metabase to the internet; put them behind VPN/SSO.
- **Reporting DB connections:** Instead of full read access to the production DB, open only the needed views to BI tools.
- **Bulk extraction detection:** Raise an alert when unusual bulk exports go out from BI tools.

## References

- BleepingComputer, Mathspace discloses data breach affecting over 1 million people (2026.9.7): https://www.bleepingcomputer.com/news/security/mathspace-discloses-data-breach-affecting-over-1-million-people/
- BleepingComputer, Trezor data breach impact now reaches 81,000 customers (2026.9.7): https://www.bleepingcomputer.com/news/security/trezor-data-breach-impact-now-reaches-81-000-customers/
- Privacy Guides, Data Breach Roundup (Sep 4 - 10, 2026) (2026.9.11): https://www.privacyguides.org/news/2026/09/11/data-breach-roundup-sep-4-10-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
