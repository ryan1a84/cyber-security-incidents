# [Incident Record] Apollo Global Management (private equity, US)

> Summary: Names, dates of birth, addresses and SSNs leaked (number of people undisclosed). Cloud platform accessed via social engineering.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0821-APOLLO |
| Target | Apollo Global Management (private equity, US) |
| Category | Overseas |
| Occurred | 7.6~7.10 |
| Disclosed | 8.21 |
| Type | Data leak |
| Damage | Names, dates of birth, addresses and SSNs leaked (number of people undisclosed) |
| Cause | Cloud platform accessed via social engineering |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Apollo, with about $1 trillion in assets under management, said in a filing with the California Attorney General that a "social engineering incident" led to a breach of some cloud platforms and the leak of SSNs and other data [Official]. In the same period, a voice phishing (vishing) campaign (UNC6671) targeting financial firms continued [Reported].

## 2. Attack Techniques

- There was unauthorized access to "certain cloud platforms" from July 6 to 10, and the scope of leaked data was determined on August 12. [Official] ([The Register, $1T investment giant Apollo breached after social engineering attack (2026.08)](https://www.theregister.com/cyber-crime/2026/08/24/1t-investment-giant-apollo-breached-after-social-engineering-attack/5291609))
- Leaked items are name, date of birth, contact details, home address and SSN; the number affected was not disclosed. [Official] ([TechCrunch, Private equity firm Apollo confirms data breach amid hacking wave targeting financial giants (2026.08)](https://techcrunch.com/2026/08/21/private-equity-firm-apollo-confirms-data-breach-amid-hacking-wave-targeting-financial-giants/))
- UNC6671, tracked by Google, calls employees impersonating the help desk and gets them to enter passwords and MFA codes on fake login pages; Reuters reported that Apollo was also a target. [Reported] ([TechCrunch, Private equity firm Apollo confirms data breach amid hacking wave targeting financial giants (2026.08)](https://techcrunch.com/2026/08/21/private-equity-firm-apollo-confirms-data-breach-amid-hacking-wave-targeting-financial-giants/))
- Apollo did not identify the attack group. [Reported] ([The Register, $1T investment giant Apollo breached after social engineering attack (2026.08)](https://www.theregister.com/cyber-crime/2026/08/24/1t-investment-giant-apollo-breached-after-social-engineering-attack/5291609))

## 3. Prevention Checkpoints

- **Help desk and MFA:** Verify identity through a separate channel for MFA re-enrollment or password resets requested by phone, and switch to phishing-resistant MFA (FIDO2).
- **SaaS sessions:** Detect bulk exports right after SSO logins from new devices or locations.
- **Reducing damage:** Minimize permission to view SSN fields in cloud HR data.

## References

- TechCrunch, Private equity firm Apollo confirms data breach amid hacking wave targeting financial giants (2026.08.21): https://techcrunch.com/2026/08/21/private-equity-firm-apollo-confirms-data-breach-amid-hacking-wave-targeting-financial-giants/
- The Register, $1T investment giant Apollo breached after social engineering attack (2026.08.24): https://www.theregister.com/cyber-crime/2026/08/24/1t-investment-giant-apollo-breached-after-social-engineering-attack/5291609

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
