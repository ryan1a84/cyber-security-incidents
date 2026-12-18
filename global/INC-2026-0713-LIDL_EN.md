# [Incident Record] Lidl (Germany)

> Summary: Customer information of online shops in Germany, Belgium and the Netherlands. Files kept by an IT outsourced processor leaked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0713-LIDL |
| Target | Lidl (Germany) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.13 |
| Type | Data leak |
| Damage | Names, dates of birth and phone numbers of online shop customers in Germany, Belgium and the Netherlands leaked |
| Cause | Separately stored customer files leaked through a breach of an IT outsourced processor |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- German retailer Lidl notified online shop customers in Germany, Belgium and the Netherlands of a personal data leak by email [Official]. It did not disclose the number of affected people.
- It was not the online shop system but customer files kept separately by an IT outsourced processor that were compromised. The outsourced processor reported it to the police.
- The company's notification email went out the week before the first report on July 13. We could not confirm the exact date, so the first report date is recorded as the disclosure date.

## 2. Attack Techniques

- An unidentified attacker briefly accessed customer data files stored separately at the outsourced processor and took some of them. [Official] ([BleepingComputer, Lidl discloses online shop breach after service provider hack (2026.07)](https://bleepingcomputer.com/news/security/lidl-discloses-online-shop-breach-after-service-provider-hack))
- It said the online shop system itself was not affected. [Official] ([BleepingComputer, Lidl discloses online shop breach after service provider hack (2026.07)](https://bleepingcomputer.com/news/security/lidl-discloses-online-shop-breach-after-service-provider-hack))
- Leaked items are salutation, name, phone number, email, date of birth and customer number; passwords, addresses and payment information were not included. [Official] ([BleepingComputer, Lidl discloses online shop breach after service provider hack (2026.07)](https://bleepingcomputer.com/news/security/lidl-discloses-online-shop-breach-after-service-provider-hack))
- The name of the outsourced processor and the intrusion method were not disclosed. [Reported] ([Privacy Guides, Data Breach Roundup (July 10 - 16, 2026) (2026.07)](https://privacyguides.org/news/2026/07/17/data-breach-roundup-july-10-16-2026))

## 3. Prevention Checkpoints

- **Outsourced processor copies:** Put the list of customer data copies taken by the outsourced processor for its work, and their retention periods, into the contract and check them.
- **File exfiltration:** Also obtain logs of access to customer files on the outsourced processor's side and review anomalous access together.

## References

- BleepingComputer, Lidl discloses online shop outsourced processor breach (2026.7.13): https://bleepingcomputer.com/news/security/lidl-discloses-online-shop-breach-after-service-provider-hack
- Privacy Guides, Data Breach Roundup July 10-16 (2026.7.17): https://privacyguides.org/news/2026/07/17/data-breach-roundup-july-10-16-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
