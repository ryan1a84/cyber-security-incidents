# [Incident Record] VodafoneZiggo via Frontwave (voucher partner, Netherlands)

> Summary: About 148,000 customers and staff: names, emails, customer numbers. Breach of voucher partner Frontwave, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-FRONTWAVE-VODAFONEZIGGO |
| Target | VodafoneZiggo via Frontwave (voucher partner, Netherlands) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.16 |
| Type | Data leak |
| Damage | About 148,000 customers and staff: names, emails, customer numbers |
| Cause | Breach of voucher partner Frontwave, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Frontwave, the voucher partner of telecom operator VodafoneZiggo, was attacked and data of about 148,000 customers and employees leaked. It was disclosed on Dec 16. [Reported]
- Names, emails, customer numbers, voucher data and some mobile numbers are involved, but not passwords, bank or address data. Voucher redemption was paused. [Reported]

## 2. Attack Techniques

- The voucher partner was breached, not the telecom operator itself. [Reported] ([BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12)](https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12)](https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0))
- Where we looked: BusinessWise.

## 3. Prevention Checkpoints

- **Minimize vendor data:** Send vendors only the customer fields the job needs, and get proof of deletion once it is done.
- **Vendor access control:** Split query rights in vendor systems by task and require by contract that bulk downloads also alert you.
- **Phishing notice:** Tell affected customers which fields leaked and where to report suspicious contacts.

## References

- BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12.25): https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
