# [Incident Record] Napoleon Perdis (outsourced provider Retail Express, Australia)

> Summary: Retail Express, entrusted with customer records, was breached for 7 months, leaking data of 339,000 customers of the cosmetics company. Provider's intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1017-NAPOLEON-PERDIS |
| Target | Napoleon Perdis (outsourced provider Retail Express, Australia) |
| Category | Overseas |
| Occurred | 2025.11 |
| Disclosed | 10.17 |
| Type | Data leak |
| Damage | Names, dates of birth, addresses and purchase history of about 339,000 customers |
| Cause | Breach of Retail Express, the outsourced provider storing customer records; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Australian cosmetics company Napoleon Perdis announced that data of about 339,055 customers was leaked due to a breach of Retail Express, the external provider that stored its customer records [Official].
- Retail Express said an outsider had access from November 2025 to June 2026, and confirmed the details in August [Official].
- Names, dates of birth, emails, phone numbers, addresses and purchase history were included; cards, accounts and passwords were not. The incident was reported to the Office of the Australian Information Commissioner (OAIC) [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- How the Retail Express system was breached and whether other client companies were affected were not disclosed. The system has been permanently shut down. [Reported] ([ABC News, Napoleon Perdis data breach affects 340,000 of the cosmetics company's clients (2026.10.17)](https://www.abc.net.au/news/2026-10-17/napoleon-perdis-cyber-attack-cosmetics-company-300000/107279426))
- Where we looked: ABC News report covering the company's customer notice.

## 3. Prevention Checkpoints

- **Outsourced providers:** Include access logging and breach notification obligations in contracts with providers entrusted with customer records, and audit them regularly.
- **Catch it earlier:** To reduce access that went unnoticed for 7 months, obtain administrator access and bulk lookup logs from outsourced systems.
- **Data minimization:** Delete old customer records no longer in use from outsourced systems.

## References

- ABC News, Napoleon Perdis data breach affects 340,000 of the cosmetics company's clients (2026.10.17): https://www.abc.net.au/news/2026-10-17/napoleon-perdis-cyber-attack-cosmetics-company-300000/107279426

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
