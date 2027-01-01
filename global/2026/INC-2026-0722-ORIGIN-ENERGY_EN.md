# [Incident Record] Origin Energy (Australia)

> Summary: Customer information leaked at an Australian energy company. Names, addresses, dates of birth, last card digits. Attacker threatens publication; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0722-ORIGIN-ENERGY |
| Target | Origin Energy (Australia) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.22 |
| Type | Data leak |
| Damage | Customer names, addresses, dates of birth and last 4 card digits leaked |
| Cause | Unauthorized access by an unidentified attacker; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Australian energy company Origin Energy said on July 22 that it was investigating possible unauthorized access to customer data, and confirmed the breach the next day [Official].
- Of about 4.8 million customers, the extent of impact could not initially be determined; it was later reported as about 900,000 people [Reported].
- An attacker called "John Doe" told the media it had data on 2 million people and threatened to publish it unless the company negotiated within two weeks [Claimed].

## 2. Attack Techniques

- The company confirmed that an unidentified attacker accessed some customer data. [Official] ([BleepingComputer, Australian energy provider Origin says data breach exposes client data (2026.07)](https://bleepingcomputer.com/news/security/australian-energy-provider-origin-says-data-breach-exposes-client-data))
- Possibly leaked items are names, addresses, dates of birth, phone numbers, account information, last 4 card digits and last 3 bank account digits. The company said the financial information is incomplete and cannot be used for account takeover or fraudulent payments. [Official] ([BleepingComputer, Australian energy provider Origin says data breach exposes client data (2026.07)](https://bleepingcomputer.com/news/security/australian-energy-provider-origin-says-data-breach-exposes-client-data))
- Affected customers were confirmed at about 900,000. [Reported] ([BlackFog, The State of Ransomware July 2026 (2026.08)](https://www.blackfog.com/the-state-of-ransomware-july-2026/))
- The attacker claimed to have data on about 2 million customers and opened an extortion site demanding negotiation via Signal. [Claimed] ([BleepingComputer, Australian energy provider Origin says data breach exposes client data (2026.07)](https://bleepingcomputer.com/news/security/australian-energy-provider-origin-says-data-breach-exposes-client-data))
- Where we looked: BleepingComputer, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** List the external paths that reach the customer DB (customer portal, outsourced processor integrations, admin accounts) and check their access rights.
- **Bulk queries:** Set criteria for detecting bulk queries and exfiltration of customer account information.

## References

- BleepingComputer, Australian energy provider Origin says data breach exposes client data (2026.7.23): https://bleepingcomputer.com/news/security/australian-energy-provider-origin-says-data-breach-exposes-client-data
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
