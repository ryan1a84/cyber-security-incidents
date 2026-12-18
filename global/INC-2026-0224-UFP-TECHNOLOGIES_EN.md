# [Incident Record] UFP Technologies (USA)

> Summary: Data stolen and destroyed in billing and shipping label IT systems. Cyberattack, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0224-UFP-TECHNOLOGIES |
| Target | UFP Technologies (USA) |
| Category | Overseas |
| Occurred | 2.14 |
| Disclosed | 2.24 |
| Type | Data theft/destruction |
| Damage | Data stolen and destroyed in billing and shipping label IT systems |
| Cause | Cyberattack, intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Single-use medical device maker UFP Technologies disclosed to the SEC that some data was stolen and destroyed in a breach of its IT systems [Official]. Billing and shipping label systems were affected, but it said operations continued using alternative procedures and backups [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The company said it detected suspicious activity in its IT systems on February 14, isolated the affected systems, and that the attacker was removed. [Official] ([BankInfoSecurity, Medical Device Maker Reports Data Theft Hack to SEC (2026.2)](https://www.bankinfosecurity.com/medical-device-maker-reports-data-theft-hack-to-sec-a-30847))
- It said some data was stolen or destroyed, and that the affected systems were those for billing and label printing for customer shipments. [Official] ([BankInfoSecurity, Medical Device Maker Reports Data Theft Hack to SEC (2026.2)](https://www.bankinfosecurity.com/medical-device-maker-reports-data-theft-hack-to-sec-a-30847))
- It said operations continued with contingency plans and backups, the financial impact is not material, and a substantial part of response costs will be covered by insurance. It did not answer whether ransomware was involved. [Official] ([BankInfoSecurity, Medical Device Maker Reports Data Theft Hack to SEC (2026.2)](https://www.bankinfosecurity.com/medical-device-maker-reports-data-theft-hack-to-sec-a-30847))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the manufacturer's IT remote access, externally exposed points and admin accounts.
- **Shipping continuity:** For systems that block shipping, such as billing and label systems, test offline backups and manual fallback procedures in advance.

## References

- BankInfoSecurity, Medical Device Maker Reports Data Theft Hack to SEC (2026.2): https://www.bankinfosecurity.com/medical-device-maker-reports-data-theft-hack-to-sec-a-30847
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
