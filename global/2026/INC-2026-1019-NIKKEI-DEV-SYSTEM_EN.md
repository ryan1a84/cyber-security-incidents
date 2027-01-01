# [Incident Record] Nikkei (닛케이) (development system, Japan)

> Summary: Third incident in a month. Entered a development system with stolen credentials and accessed 1.83 million records.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1019-NIKKEI-DEV-SYSTEM |
| Target | Nikkei (development system, Japan) |
| Category | Overseas |
| Occurred | 10.7 |
| Disclosed | 10.19 |
| Type | Data leak |
| Damage | 1.83 million records accessed, of which about 150,000 include identifying information |
| Cause | Access to development system and cloud data with stolen credentials |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Nikkei announced its third breach in a month and reported to the Personal Information Protection Commission on October 11 [Official].
- A development system was accessed in the early hours of October 7, exposing 1.83 million records, about 150,000 of which contained one or more of name, email, address, phone number, or date of birth [Official].
- There was no card information, and as of October 16 it said there were no signs of data misuse or online publication [Official].

## 2. Attack Techniques

- A development system on the internal network was accessed with stolen credentials, and the personal data was stored in the cloud. [Official] ([BleepingComputer, Nikkei discloses third data breach in a month, 1.8M records exposed (2026.10.19)](https://bleepingcomputer.com/news/security/nikkei-discloses-third-data-breach-in-a-month-18m-records-exposed))
- The credentials were revoked, but how they were stolen is under investigation. [Reported] ([BleepingComputer, Nikkei discloses third data breach in a month, 1.8M records exposed (2026.10.19)](https://bleepingcomputer.com/news/security/nikkei-discloses-third-data-breach-in-a-month-18m-records-exposed))

## 3. Prevention Checkpoints

- **Development system credentials:** Give development system accounts and keys expiry dates and MFA, and remove their access to production data.
- **Test data:** Use pseudonymized or synthetic data instead of real data in development environments.
- **Chain of incidents:** Since three incidents followed within a month, investigate the causes of employee account takeover (phishing, infostealers) together.

## References

- BleepingComputer, Nikkei discloses third data breach in a month, 1.8M records exposed (2026.10.19): https://bleepingcomputer.com/news/security/nikkei-discloses-third-data-breach-in-a-month-18m-records-exposed

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
