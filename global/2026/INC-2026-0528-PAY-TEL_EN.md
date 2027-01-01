# [Incident Record] Pay Tel (correctional facility calling service, USA)

> Summary: Over 300,000 IDs of callers, including inmates' families, exposed. Azure storage publicly accessible without authentication.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0528-PAY-TEL |
| Target | Pay Tel (correctional facility calling service, USA) |
| Category | Overseas |
| Occurred | Undisclosed (tip-off 5.7) |
| Disclosed | 5.28 |
| Type | Data exposure |
| Damage | Over 300,000 IDs such as driver's licenses exposed |
| Cause | Azure storage open without a password |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A TechCrunch report on May 28 revealed that storage of Pay Tel, a US correctional facility calling service, had been open without a password [Reported]. The company did not officially acknowledge it [Reported].

## 2. Attack Techniques

- A storage server on Microsoft Azure was open to the web without a password. [Reported] ([TechCrunch, A security lapse at prison payphone service Pay Tel exposed over 300,000 callers' driver's licenses (2026.05.28)](https://techcrunch.com/2026/05/28/a-security-lapse-at-prison-payphone-service-pay-tel-publicly-exposed-over-300000-callers-drivers-licenses/))
- It contained over 300,000 copies of IDs such as driver's licenses, profile photos with location data, and inmates' texts, notes and financial records. [Reported] ([TechCrunch, A security lapse at prison payphone service Pay Tel exposed over 300,000 callers' driver's licenses (2026.05.28)](https://techcrunch.com/2026/05/28/a-security-lapse-at-prison-payphone-service-pay-tel-publicly-exposed-over-300000-callers-drivers-licenses/))
- UpGuard reported it on May 7, and the server was locked down a few days later. [Reported] ([TechCrunch, A security lapse at prison payphone service Pay Tel exposed over 300,000 callers' driver's licenses (2026.05.28)](https://techcrunch.com/2026/05/28/a-security-lapse-at-prison-payphone-service-pay-tel-publicly-exposed-over-300000-callers-drivers-licenses/))
- This is the second incident in two years, following ransomware in June 2025. [Reported] ([TechCrunch, A security lapse at prison payphone service Pay Tel exposed over 300,000 callers' driver's licenses (2026.05.28)](https://techcrunch.com/2026/05/28/a-security-lapse-at-prison-payphone-service-pay-tel-publicly-exposed-over-300000-callers-drivers-licenses/))

## 3. Prevention Checkpoints

- **Cloud storage:** Block anonymous access to Azure storage with subscription-level policies and automatically check for public containers.
- **Handling external reports:** Have a procedure to block immediately upon a report and decide on notifying users and regulators.

## References

- TechCrunch, A security lapse at prison payphone service Pay Tel exposed over 300,000 callers' driver's licenses (2026.05.28): https://techcrunch.com/2026/05/28/a-security-lapse-at-prison-payphone-service-pay-tel-publicly-exposed-over-300000-callers-drivers-licenses/
- Privacy Guides, Data Breach Roundup (May 22 - 28, 2026) (2026.05.29): https://www.privacyguides.org/news/2026/05/29/data-breach-roundup-may-22-28-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
