# [Incident Record] Ledger and others via Global-e (Israel)

> Summary: A cloud breach at payment provider Global-e exposed buyer information for Ledger and several other brands.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0105-GLOBAL-E-LEDGER |
| Target | Ledger and others via Global-e (Israel) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.5 |
| Type | Supply chain |
| Damage | Names and contact details of buyers of Ledger and several other brands exposed |
| Cause | Cloud breach at the payment provider (Merchant of Record) |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The cloud systems of Israel's Global-e, which handles payments for cross-border sales, were breached, exposing order information of buyers of hardware wallet maker Ledger and several other brands [Official]. The number of affected people was not disclosed.

## 2. Attack Techniques

- Global-e said it identified threat activity in its cloud environment and immediately isolated the affected systems. [Official] ([BleepingComputer, Ledger customers impacted by third-party Global-e data breach (2026.1)](https://www.bleepingcomputer.com/news/security/ledger-customers-impacted-by-third-party-global-e-data-breach/))
- These systems held buyer order data for several brands, and Ledger said it was not the only one affected. [Reported] ([BleepingComputer, Ledger customers impacted by third-party Global-e data breach (2026.1)](https://www.bleepingcomputer.com/news/security/ledger-customers-impacted-by-third-party-global-e-data-breach/))
- Ledger buyers' names and contact details were exposed; the company said payment and account information and recovery phrases (seeds) were not involved. [Official] ([BleepingComputer, Ledger customers impacted by third-party Global-e data breach (2026.1)](https://www.bleepingcomputer.com/news/security/ledger-customers-impacted-by-third-party-global-e-data-breach/))
- How Global-e was breached has not been disclosed; Ledger urged caution against phishing targeting the exposed information. [Reported] ([BleepingComputer, Ledger customers impacted by third-party Global-e data breach (2026.1)](https://www.bleepingcomputer.com/news/security/ledger-customers-impacted-by-third-party-global-e-data-breach/))

## 3. Prevention Checkpoints

- **Payment provider review:** Put cloud access controls and breach notification deadlines for payment and order providers holding customer data into contracts.
- **Minimize transferred data:** Send providers only the order fields needed for shipping and payment.
- **Phishing preparedness:** Immediately issue warnings about impersonating emails and texts to affected customers.

## References

- BleepingComputer, Ledger customers impacted by third-party Global-e data breach (2026.1): https://www.bleepingcomputer.com/news/security/ledger-customers-impacted-by-third-party-global-e-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
