# [Incident Record] Korea Digital Exchange (한국디지털거래소) (Flybit internal groupware)

> Summary: Names, resident registration numbers, contact details, etc. of 40 customers. Unauthorized external access to a mailbox on groupware supplied by Daou Tech; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1105-FLYBIT |
| Target | Korea Digital Exchange (Flybit internal groupware) |
| Category | Domestic |
| Occurred | 11.1 |
| Disclosed | 11.5 |
| Type | Unauthorized access to groupware mail |
| Damage | Names, resident registration numbers, contact details, etc. of 40 customers |
| Cause | Unauthorized external access to a mailbox on groupware supplied by Daou Tech; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.1: There was unauthorized external access to the internal groupware via groupware operator Daou Tech (다우기술). [Reported]
- 11.5: It first posted an apology on its website and revised it on the 10th. It stated that data of 40 customers attached to an email requesting information from a tax-related authority was leaked. [Reported]
- 11.12: It was reported that the leaked items are names, resident registration numbers, contact details, corporate names and business registration numbers, and that the company said there was no intrusion into internal systems and customer assets are safe. [Reported]
- 11.12: The company verified the intrusion information with the groupware operator and requested an investigation by the Korean National Police Agency's cyber investigation team. [Reported]

## 2. Attack Techniques

- A mailbox on the Daou Tech–supplied groupware used by an employee was breached, and a list of individuals subject to the tax authority's financial information request went outside. [Reported] ([Money Today (머니투데이), Small crypto exchange Flybit hacked, personal data of 40 customers leaked (2026.11.12)](https://www.mt.co.kr/en/stock/2026/11/12/2026111219085398341))
- It noticed the anomaly through an email sent by an unidentified external company, and confirmed the mail breach during the investigation. [Reported] ([Money Today, Small crypto exchange Flybit hacked, personal data of 40 customers leaked (2026.11.12)](https://www.mt.co.kr/en/stock/2026/11/12/2026111219085398341))
- It was reported that unauthorized external access occurred on November 1 via groupware operator Daou Tech. Whether it was account takeover or a service vulnerability has not been revealed. [Reported] ([Dealsite (딜사이트), Trading system intact but customer data 'pouring out'… the 'side door' breached in Coinone security (2026.11.18)](https://dealsite.co.kr/articles/172859))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Money Today; Dealsite; Flybit notice (original not found by search); related reports on Daou Office

## 3. Prevention Checkpoints

- **Cause undisclosed:** Reconcile mailbox access records (login IPs, sessions, API calls) with the groupware operator to determine whether it was account takeover or a breach on the service side.
- **Cause undisclosed:** Do not leave attachments containing resident registration numbers, such as replies to the tax authority, in groupware mailboxes; delete them after sending or store them encrypted.

## References

- Money Today, Small crypto exchange Flybit hacked, personal data of 40 customers leaked (2026.11.12): https://www.mt.co.kr/en/stock/2026/11/12/2026111219085398341
- Dealsite, Trading system intact but customer data 'pouring out'… the 'side door' breached in Coinone security (2026.11.18): https://dealsite.co.kr/articles/172859

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
