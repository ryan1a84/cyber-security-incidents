# [Incident Record] HungerRush (restaurant ordering/POS platform, US)

> Summary: A restaurant ordering platform's email marketing account was breached with vendor credentials, and extortion emails were sent to patrons.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0304-HUNGERRUSH |
| Target | HungerRush (restaurant ordering/POS platform, US) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.4 |
| Type | Data leak |
| Damage | Restaurant patrons' contact details leaked; extortion emails mass-sent from company email addresses |
| Cause | Email marketing account accessed with credentials stolen from a vendor |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Extortion emails were mass-sent to patrons from the email addresses of HungerRush, an ordering/POS platform used by over 16,000 restaurants [Reported].
- The company said customer contact details were accessed through a compromise of its email marketing service account [Official].

## 2. Attack Techniques

- The company said the attacker got into the email marketing service account using stolen credentials of an external vendor. [Official] ([BleepingComputer, Hacker mass-mails HungerRush extortion emails to restaurant patrons (2026.3)](https://www.bleepingcomputer.com/news/security/hacker-mass-mails-hungerrush-extortion-emails-to-restaurant-patrons/))
- The accessed information was name, email, postal address and phone number; it denied claims that passwords, SSNs or card information were exposed. [Official] ([BleepingComputer, Hacker mass-mails HungerRush extortion emails to restaurant patrons (2026.3)](https://www.bleepingcomputer.com/news/security/hacker-mass-mails-hungerrush-extortion-emails-to-restaurant-patrons/))
- The first extortion email was sent from a support@ address, and a second email was sent three hours later from another company address. [Reported] ([BleepingComputer, Hacker mass-mails HungerRush extortion emails to restaurant patrons (2026.3)](https://www.bleepingcomputer.com/news/security/hacker-mass-mails-hungerrush-extortion-emails-to-restaurant-patrons/))
- The company said it was unrelated to an infostealer infection of an employee PC in October 2025. [Official] ([BleepingComputer, Hacker mass-mails HungerRush extortion emails to restaurant patrons (2026.3)](https://www.bleepingcomputer.com/news/security/hacker-mass-mails-hungerrush-extortion-emails-to-restaurant-patrons/))

## 3. Prevention Checkpoints

- **Marketing SaaS accounts:** Apply MFA also to email-sending accounts used by vendors and eliminate shared accounts.
- **Bulk send monitoring:** Raise alerts for sends with unusual recipient counts or sender addresses.
- **Reducing damage:** Keep only contact details in email tools and do not put other customer information there.

## References

- BleepingComputer, Hacker mass-mails HungerRush extortion emails to restaurant patrons (2026.3.4): https://www.bleepingcomputer.com/news/security/hacker-mass-mails-hungerrush-extortion-emails-to-restaurant-patrons/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
