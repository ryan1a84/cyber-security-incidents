# [Incident Record] Dutch insurers via Serrala (payment software, Germany)

> Summary: Payment data: Menzis ~115,000, Achmea brands ~198,000. Access to a premium-billing software vendor, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-SERRALA |
| Target | Dutch insurers via Serrala (payment software, Germany) |
| Category | Overseas |
| Occurred | 12.23 |
| Disclosed | 12.23 |
| Type | Supply chain |
| Damage | Payment data: Menzis ~115,000, Achmea brands ~198,000 |
| Cause | Access to a premium-billing software vendor, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On Dec 23 outsiders accessed systems of payment processor Serrala, and payment data of Dutch insurers' customers may have been viewed. [Reported]
- Affected: health insurer Menzis (about 115,000), Achmea brands Zilveren Kruis, Centraal Beheer, Interpolis, De Friesland and FBTO (about 198,000 in total), and Dela. [Reported]

## 2. Attack Techniques

- Data of several insurers were reached at once through the software vendor that processes payment requests. [Reported] ([BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12)](https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12)](https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0))
- Where we looked: BusinessWise.

## 3. Prevention Checkpoints

- **Minimize vendor data:** Send vendors only the customer fields the job needs, and get proof of deletion once it is done.
- **Isolate tenants:** Split keys and storage per tenant so one breached customer or shared tool does not open the rest.
- **Fake payment requests:** Expect fake payment requests; have customers check bills in the official app.

## References

- BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12.25): https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
