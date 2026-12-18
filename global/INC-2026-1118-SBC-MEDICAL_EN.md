# [Incident Record] SBC Medical Group (aesthetic medicine, Japan)

> Summary: About 1.62 million customers and patients, about 20,000 staff records. Unauthorized access to the website system DB, misuse of a booking platform admin account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1118-SBC-MEDICAL |
| Target | SBC Medical Group (aesthetic medicine, Japan) |
| Category | Overseas |
| Occurred | Undisclosed (discovered 11.16) |
| Disclosed | 11.18 |
| Type | Data leak |
| Damage | About 1.62 million customers and patients, about 20,000 staff records |
| Cause | Unauthorized access to the website system DB, misuse of a booking platform admin account |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Nasdaq-listed Japanese aesthetic medicine group SBC Medical Group confirmed exfiltration of customer information in an SEC 8-K on November 18 [Official].
- Information on about 1.62 million customers and patients, about 20,000 staff accounts, and bank account and tax information of 459 employees was affected [Reported].

## 2. Attack Techniques

- There was unauthorized access to the DB of a website system run by a Japanese subsidiary, discovered on November 16. [Official] ([BleepingComputer, Hackers steal data of 1.6 million SBC Medical Group customers (2026.11)](https://www.bleepingcomputer.com/news/security/hackers-steal-data-of-16-million-sbc-medical-group-customers/))
- On the same day, unauthorized access to clinic admin accounts on Tribeau, an external booking platform used by 56 clinics, was also reported. [Reported] ([BleepingComputer, Hackers steal data of 1.6 million SBC Medical Group customers (2026.11)](https://www.bleepingcomputer.com/news/security/hackers-steal-data-of-16-million-sbc-medical-group-customers/))
- The company said the intrusion method and full scope are under investigation. [Official] ([BleepingComputer, Hackers steal data of 1.6 million SBC Medical Group customers (2026.11)](https://www.bleepingcomputer.com/news/security/hackers-steal-data-of-16-million-sbc-medical-group-customers/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check web system paths reaching the member DB and DB account privileges.
- **External booking platform:** Apply MFA to clinic admin accounts and eliminate shared accounts.
- **Treatment information:** Separate sensitive information such as treatment names and image file names from the member DB.

## References

- BleepingComputer, Hackers steal data of 1.6 million SBC Medical Group customers (2026.11.19): https://www.bleepingcomputer.com/news/security/hackers-steal-data-of-16-million-sbc-medical-group-customers/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
