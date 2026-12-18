# [Incident Record] French Ministry of Economy and Finance, Directorate General of Public Finances DGFiP (France)

> Summary: Tax data of 678,000 individuals and businesses leaked. Compromise through an "access point"; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0814-FRANCE-DGFIP |
| Target | French Ministry of Economy and Finance, Directorate General of Public Finances DGFiP (France) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 8.14 |
| Type | Data leak |
| Damage | Tax data of 678,000 individuals and businesses leaked |
| Cause | Compromise through an "access point"; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The French Ministry of Economy and Finance disclosed a tax data leak [Official]. The attacker "ZeroBytes" posted a sale listing on a hacking forum on August 12, and the government's figure is 678,000 people [Reported].

## 2. Attack Techniques

- The ministry said 678,000 individuals and businesses were affected and that the "access point" used had been closed. [Official] ([BleepingComputer, French tax authority data breach affects 678,000 individuals (2026.08)](https://www.bleepingcomputer.com/news/security/french-tax-authority-data-breach-affects-678-000-individuals/))
- Leaked items are reference taxable income, household quotient and withholding rate, business name and SIREN number, and property cadastral data; it said online account passwords were not included. [Official] ([BleepingComputer, French tax authority data breach affects 678,000 individuals (2026.08)](https://www.bleepingcomputer.com/news/security/french-tax-authority-data-breach-affects-678-000-individuals/))
- ZeroBytes claimed access to data on about 20 million people and theft of records on over 2 million, but this is unverified. [Claimed] ([BleepingComputer, French tax authority data breach affects 678,000 individuals (2026.08)](https://www.bleepingcomputer.com/news/security/french-tax-authority-data-breach-affects-678-000-individuals/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BleepingComputer (citing the ministry's announcement).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Fully inventory the external "access points" (outsourced/linked accounts, APIs) that reach tax data.
- **Detection:** Detect bulk tax data lookups grouped by account, and make monitoring of hacking forum sale posts routine.

## References

- BleepingComputer, French tax authority data breach affects 678,000 individuals (2026.08.17): https://www.bleepingcomputer.com/news/security/french-tax-authority-data-breach-affects-678-000-individuals/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
