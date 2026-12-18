# [Incident Record] Sefas (bank document software company, Frost Bank customer data, US)

> Summary: Breach notice of Social Security numbers of 191,848 Frost Bank customers. Unauthorized access to an outsourced processor's support SFTP server.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0520-SEFAS-FROST-BANK |
| Target | Sefas (bank document software company, Frost Bank customer data, US) |
| Category | Overseas |
| Occurred | 2025.12 – April |
| Disclosed | 5.20 |
| Type | Data leak |
| Damage | Social Security numbers, account and loan numbers of 191,848 people in Texas |
| Cause | Unauthorized access to the support SFTP server of an outsourced software company |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On May 20, banking software company Sefas issued breach notices to 191,848 Texas residents on behalf of its client Frost Bank [Official]. It said there was unauthorized access to a support SFTP server between December 2025 and April 2026 [Official].

## 2. Attack Techniques

- Sefas said it identified activity consistent with unauthorized access to an SFTP server used for software support. [Official] ([Comparitech, Software maker warns 200,000 Frost Bank customers in Texas of data breach (2026.05)](https://www.comparitech.com/news/software-maker-warns-200000-frost-bank-customers-in-texas-of-data-breach/))
- The leaked items are name, Social Security number, taxpayer ID number, account and loan numbers, date of birth and address. [Official] ([Comparitech, Software maker warns 200,000 Frost Bank customers in Texas of data breach (2026.05)](https://www.comparitech.com/news/software-maker-warns-200000-frost-bank-customers-in-texas-of-data-breach/))
- Everest claimed on April 20 to have taken 250,000 Frost Bank Social Security numbers, and claimed another bank's data the same day. [Claimed] ([Comparitech, Software maker warns 200,000 Frost Bank customers in Texas of data breach (2026.05)](https://www.comparitech.com/news/software-maker-warns-200000-frost-bank-customers-in-texas-of-data-breach/))
- How the SFTP server was accessed was not disclosed. [Reported] ([Comparitech, Software maker warns 200,000 Frost Bank customers in Texas of data breach (2026.05)](https://www.comparitech.com/news/software-maker-warns-200000-frost-bank-customers-in-texas-of-data-breach/))

## 3. Prevention Checkpoints

- **Outsourced processor file transfer:** Delete customer data uploaded to an outsourced processor's SFTP once the work is done, and put the retention period in the contract.
- **SFTP server:** Apply MFA and IP restrictions to access accounts, and get alerts on bulk downloads (based on inferred path).

## References

- Comparitech, Software maker warns 200,000 Frost Bank customers in Texas of data breach (2026.05.21): https://www.comparitech.com/news/software-maker-warns-200000-frost-bank-customers-in-texas-of-data-breach/
- Comparitech, Ransomware roundup: May 2026 (2026.06): https://comparitech.com/news/ransomware-roundup-may-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
