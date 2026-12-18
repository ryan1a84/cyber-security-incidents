# [Incident Record] Eurail B.V. (유레일) (Netherlands)

> Summary: Passport numbers and more of 309,000 travelers leaked. Customer DB intrusion; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0110-EURAIL |
| Target | Eurail B.V. (Netherlands) |
| Category | Overseas |
| Occurred | 2025.12.26 |
| Disclosed | 1.10 |
| Type | Data leak |
| Damage | Passport numbers, IBANs, health data, etc. of 309,000 people leaked |
| Cause | Unauthorized access to customer DB; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- European rail pass operator Eurail B.V. announced on January 10 that a system compromise had led to unauthorized access to customer data [Official]. A later filing in the US state of Oregon put the number at 308,777 people [Reported].

## 2. Attack Techniques

- On January 10 it announced "unauthorized access to customer data due to a system compromise." [Official] ([Interrail, Data security incident (Eurail B.V. notice) (2026.1.10)](https://www.interrail.com/en/about-us/press-room/interrail-news))
- On December 26, 2025, files were exfiltrated from the network without authorization. [Reported] ([BleepingComputer, Eurail says December data breach impacts 300,000 individuals (2026.4)](https://www.bleepingcomputer.com/news/security/eurail-says-december-data-breach-impacts-300-000-individuals/amp/))
- Per the February notice, leaked items were name, passport information, ID number, IBAN, health data and contact details, and the European Commission warned of possible exposure of DiscoverEU participants' health data. [Reported] ([BleepingComputer, Eurail says December data breach impacts 300,000 individuals (2026.4)](https://www.bleepingcomputer.com/news/security/eurail-says-december-data-breach-impacts-300-000-individuals/amp/))
- The attacker posted samples on Telegram and tried to sell the data on the dark web. [Reported] ([BleepingComputer, Eurail says December data breach impacts 300,000 individuals (2026.4)](https://www.bleepingcomputer.com/news/security/eurail-says-december-data-breach-impacts-300-000-individuals/amp/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: Eurail and Interrail notices, BleepingComputer, Privacy Guides weekly roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review access paths to the customer DB holding passport and ID data, and bulk exfiltration paths.
- **Minimize retention:** Set retention periods for passport and health data of customers whose trips have ended, and delete it.

## References

- Interrail, Data security incident (Eurail B.V. notice) (2026.1.10): https://www.interrail.com/en/about-us/press-room/interrail-news
- BleepingComputer, Eurail says December data breach impacts 300,000 individuals (2026.4): https://www.bleepingcomputer.com/news/security/eurail-says-december-data-breach-impacts-300-000-individuals/amp/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
