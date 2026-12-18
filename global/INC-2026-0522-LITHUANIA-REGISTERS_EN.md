# [Incident Record] Lithuanian State Enterprise Centre of Registers (Lithuania)

> Summary: Over 600,000 national register records leaked. Login credentials of an institution with viewing rights abused; a foreign government named as being behind it.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0522-LITHUANIA-REGISTERS |
| Target | Lithuanian State Enterprise Centre of Registers (Lithuania) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 5.22 |
| Type | Data leak |
| Damage | Over 600,000 real estate and legal entity register records leaked |
| Cause | Bulk lookups using the account of an institution with viewing rights |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Lithuanian prosecutors announced a mass leak of national register data on May 22 and attributed it to a foreign government [Official]. The head of the Centre of Registers resigned [Reported].

## 2. Attack Techniques

- Over 600,000 register records were extracted using login credentials of an institution authorized to receive the data. [Official] ([Euronews, Lithuania warns mass data leak was work of foreign country (2026.05.25)](https://www.euronews.com/2026/05/25/lithuania-warns-mass-data-leak-was-work-of-foreign-country))
- The leak was mainly real estate and legal entity registers. [Official] ([Euronews, Lithuania warns mass data leak was work of foreign country (2026.05.25)](https://www.euronews.com/2026/05/25/lithuania-warns-mass-data-leak-was-work-of-foreign-country))
- Authorities blocked suspicious accounts and required new credentials from the remaining user institutions. [Official] ([Euronews, Lithuania warns mass data leak was work of foreign country (2026.05.25)](https://www.euronews.com/2026/05/25/lithuania-warns-mass-data-leak-was-work-of-foreign-country))
- An opposition lawmaker warned that addresses of intelligence officers, soldiers and diplomats may have been exposed, but this is not confirmed. [Reported] ([Euronews, Lithuania warns mass data leak was work of foreign country (2026.05.25)](https://www.euronews.com/2026/05/25/lithuania-warns-mass-data-leak-was-work-of-foreign-country))

## 3. Prevention Checkpoints

- **External institution lookup accounts:** Set per-institution lookup purposes and volume limits, and use individual-level authentication instead of shared accounts.
- **Bulk lookup detection:** Block lookups at unusual times or volumes in real time.

## References

- Euronews, Lithuania warns mass data leak was work of foreign country (2026.05.25): https://www.euronews.com/2026/05/25/lithuania-warns-mass-data-leak-was-work-of-foreign-country
- CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06): https://cert.europa.eu/publications/threat-intelligence/cb26-06/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
