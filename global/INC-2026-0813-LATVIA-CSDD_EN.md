# [Incident Record] Latvian Road Traffic Safety Directorate CSDD (Latvia)

> Summary: Personal identification numbers, vehicle and payment records of about 1.2 million people leaked. Agency system breached, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0813-LATVIA-CSDD |
| Target | Latvian Road Traffic Safety Directorate CSDD (Latvia) |
| Category | Overseas |
| Occurred | 8.8–8.9 |
| Disclosed | 8.13 |
| Type | Data leak |
| Damage | Personal identification numbers, vehicle and payment records of about 1.2 million people leaked |
| Cause | Agency system breached, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Latvia's Road Traffic Safety Directorate (CSDD) disclosed the attack on August 13 [Official]. Data of about 1.2 million people, around two-thirds of the population, was taken, and after remarks by the President, the management and supervisory board all resigned [Reported].

## 2. Attack Techniques

- The attack took place on August 8–9, and personal identification numbers, names, some addresses, license plates, vehicle information and past payment records were leaked. [Reported] ([Cybernews, Huge Latvia data breach exposes 1.2M citizens' data (2026.08)](https://cybernews.com/security/latvia-csdd-cyberattack-personal-data-stolen/))
- The agency did not report to the data protection authority and CERT.LV within 72 hours. [Reported] ([Cybernews, Huge Latvia data breach exposes 1.2M citizens' data (2026.08)](https://cybernews.com/security/latvia-csdd-cyberattack-personal-data-stolen/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Cybernews report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking external web services for payment and vehicle lookups and administrator accounts.
- **Reporting system:** Document the 72-hour post-detection reporting and notification procedure, together with the people responsible.

## References

- Cybernews, Huge Latvia data breach exposes 1.2M citizens' data (2026.08.28): https://cybernews.com/security/latvia-csdd-cyberattack-personal-data-stolen/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
