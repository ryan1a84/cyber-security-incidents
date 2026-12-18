# [Incident Record] Texas Parks and Wildlife Department (TPWD) (USA)

> Summary: Driver's license and passport numbers of 3.08 million people. Breach of the system of an outsourced processor selling hunting/fishing licenses.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0618-TEXAS-TPWD |
| Target | Texas Parks and Wildlife Department (TPWD) (USA) |
| Category | Overseas |
| Occurred | 5.13 |
| Disclosed | 6.18 |
| Type | Data leak |
| Damage | Driver's license and passport numbers of 3.08 million people |
| Cause | Breach of the system of an outsourced processor selling hunting/fishing licenses |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The system of the outsourced processor handling Texas hunting/fishing license sales was breached, and data on 3.08 million license buyers was leaked [Official].
- The state's Cyber Command detected it, and the outsourced processor's name was not disclosed [Official].
- A public agency had entrusted ID data wholesale to an outsourced processor. It is the same type as Korean public-sector outsourcing incidents [Inferred].

## 2. Attack Techniques

- Texas Cyber Command detected the incident on May 13. [Official] ([TPWD, Notification of data security incident (2026.6)](https://tpwd.texas.gov/about/notification-of-data-security-incident))
- The breached party is the licensing system outsourced processor that handles hunting/fishing license sales; its name was not disclosed. [Official] ([TPWD, Notification of data security incident (2026.6)](https://tpwd.texas.gov/about/notification-of-data-security-incident))
- Driver's license information, passport numbers, emails, phone numbers and addresses of 3,087,721 people may have been leaked. [Reported] ([BleepingComputer, Texas govt data breach exposes over 3 million driver's licenses (2026.6)](https://www.bleepingcomputer.com/news/security/texas-govt-data-breach-exposes-over-3-million-drivers-licenses/))
- SSNs, dates of birth and card data were not included, and access controls on customer profile data were strengthened immediately. [Official] ([TPWD, Notification of data security incident (2026.6)](https://tpwd.texas.gov/about/notification-of-data-security-incident))
- The intrusion method and vulnerability type on the outsourced processor's side are undisclosed.
- Where we looked: TPWD notice, BleepingComputer, SC Media.

## 3. Prevention Checkpoints

- **Outsourced licensing system:** Split the outsourced processor's permission to view entire customer profiles into task-level units.
- **ID data:** Do not collect, or tokenize, passport numbers that are not strictly needed for license sales.
- **Query monitoring:** Have the agency separately monitor bulk queries by outsourced processor accounts as well.

## References

- TPWD, Notification of data security incident (2026.6.18): https://tpwd.texas.gov/about/notification-of-data-security-incident
- BleepingComputer, Texas govt data breach exposes over 3 million driver's licenses (2026.6.19): https://www.bleepingcomputer.com/news/security/texas-govt-data-breach-exposes-over-3-million-drivers-licenses/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
