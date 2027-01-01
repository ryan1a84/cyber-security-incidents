# [Incident Record] Bits of Gold (crypto asset broker, Israel)

> Summary: ID numbers and bank account information of about 200,000 customers leaked. Breach of an external data analytics service.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0816-BITS-OF-GOLD |
| Target | Bits of Gold (crypto asset broker, Israel) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 8.16 |
| Type | Data leak |
| Damage | ID numbers and bank account information of about 200,000 customers leaked |
| Cause | Breach of an external data analytics service |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Israel's largest crypto asset broker Bits of Gold said data of about 200,000 customers was exposed through a breach of an external data analytics service [Official]. It said assets and private keys were unaffected.

## 2. Attack Techniques

- An attacker gained unauthorized access to an external (third-party) data analytics network used by the company; the company blocked the access and disconnected that system from its data sources. [Official] ([CoinDesk, Israel's largest crypto broker Bits of Gold hit by data breach affecting 200,000 customers (2026.08)](https://www.coindesk.com/tech/2026/08/17/israel-s-largest-crypto-broker-bits-of-gold-hit-by-data-breach-affecting-200-000-customers))
- Exposed items are names, national ID numbers (on par with resident registration numbers), emails, phone numbers, IPs, bank accounts and public wallet addresses; ID document copies, passwords and private keys were excluded, it said. [Official] ([CoinDesk, Israel's largest crypto broker Bits of Gold hit by data breach affecting 200,000 customers (2026.08)](https://www.coindesk.com/tech/2026/08/17/israel-s-largest-crypto-broker-bits-of-gold-hit-by-data-breach-affecting-200-000-customers))
- The company said the initial investigation suggests it is part of a larger international incident that also hit other companies. [Official] ([CoinDesk, Israel's largest crypto broker Bits of Gold hit by data breach affecting 200,000 customers (2026.08)](https://www.coindesk.com/tech/2026/08/17/israel-s-largest-crypto-broker-bits-of-gold-hit-by-data-breach-affecting-200-000-customers))
- It did not disclose the name of the analytics service provider or how that provider was breached. [Reported] ([CoinDesk, Israel's largest crypto broker Bits of Gold hit by data breach affecting 200,000 customers (2026.08)](https://www.coindesk.com/tech/2026/08/17/israel-s-largest-crypto-broker-bits-of-gold-hit-by-data-breach-affecting-200-000-customers))

## 3. Prevention Checkpoints

- **Analytics service integration:** Remove or pseudonymize ID numbers and bank accounts in customer data sent to external analytics tools.
- **Outsourced processor access:** Monitor the access scope and query volume of analytics provider accounts/tokens, and have a procedure to cut the integration immediately on anomalies.
- **Reduce damage:** Issue phishing/impersonation warnings to affected customers first.

## References

- CoinDesk, Israel's largest crypto broker Bits of Gold hit by data breach affecting 200,000 customers (2026.08.17): https://www.coindesk.com/tech/2026/08/17/israel-s-largest-crypto-broker-bits-of-gold-hit-by-data-breach-affecting-200-000-customers

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
