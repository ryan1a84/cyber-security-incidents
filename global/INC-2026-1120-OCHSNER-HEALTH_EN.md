# [Incident Record] Ochsner Health (USA)

> Summary: Patient names, Social Security numbers and health information; scale undisclosed. Unauthorized access to 2 user accounts.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1120-OCHSNER-HEALTH |
| Target | Ochsner Health (USA) |
| Category | Overseas |
| Occurred | 9.18–9.21 |
| Disclosed | 11.20 |
| Type | Data leak |
| Damage | Patient names, Social Security numbers and health information; scale undisclosed |
| Cause | Unauthorized access to 2 user accounts |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Louisiana nonprofit health group Ochsner Health announced that patient information was exposed through unauthorized access to 2 user accounts [Official].
- The number of affected people is still being tallied and notification letters have not yet been sent [Reported].

## 2. Attack Techniques

- From September 18 to 21, a third party accessed 2 user accounts, and on October 1 forensics confirmed exposure and possible copying of patient information. [Official] ([HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11)](https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/))
- On November 18 it finalized the affected items (names, personal details, Social Security numbers, health information). [Official] ([HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11)](https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/))

## 3. Prevention Checkpoints

- **Account protection:** Apply phishing-resistant MFA to email and work accounts.
- **Anomalous logins:** Tie patient data access following a login from a new location or new device into alerts.

## References

- HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11.20): https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
