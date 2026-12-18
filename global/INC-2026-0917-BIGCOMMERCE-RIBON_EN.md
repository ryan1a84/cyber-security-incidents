# [Incident Record] BigCommerce merchant stores (via the Ribon app, USA)

> Summary: Credentials of a third-party app on a commerce SaaS were stolen, leading to customer data leaks at several merchant stores and script injection. The platform itself was unaffected.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0917-BIGCOMMERCE-RIBON |
| Target | BigCommerce merchant stores (via the Ribon app, USA) |
| Category | Overseas |
| Occurred | 9.13 |
| Disclosed | 9.17 |
| Type | Supply chain |
| Damage | Merchant store customer data leaked, malicious scripts injected into some stores |
| Cause | Credentials and app keys of the third-party app Ribon stolen |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- BigCommerce is a US e-commerce SaaS. On September 17 it confirmed that credentials for the third-party merchant apps Ribon and Ribon 1.5 had been stolen and took the apps down [Official]. Several merchant stores, including Master of Malt in the UK, announced customer data leaks [Reported].

## 2. Attack Techniques

- The attacker stole credentials for the Ribon and Ribon 1.5 apps (operated by a Fastr affiliate) and inserted malicious scripts into some merchant store pages. [Official] ([BleepingComputer, BigCommerce alerts merchants of data breach linked to Ribon apps (2026.9)](https://www.bleepingcomputer.com/news/security/bigcommerce-alerts-merchants-of-data-breach-linked-to-ribon-apps/))
- With the stolen app keys, the attacker also accessed existing customer records in the BigCommerce environment from September 13 to 17. [Reported] ([BleepingComputer, BigCommerce alerts merchants of data breach linked to Ribon apps (2026.9)](https://www.bleepingcomputer.com/news/security/bigcommerce-alerts-merchants-of-data-breach-linked-to-ribon-apps/))
- BigCommerce removed the apps immediately and notified affected stores directly, saying its own platform was not breached and that passwords and card data are stored separately and did not leak. [Official] ([BleepingComputer, BigCommerce alerts merchants of data breach linked to Ribon apps (2026.9)](https://www.bleepingcomputer.com/news/security/bigcommerce-alerts-merchants-of-data-breach-linked-to-ribon-apps/))
- Master of Malt said names, emails, phone numbers and shipping addresses leaked, that it could spread to hundreds of stores, and reported to the UK ICO. [Reported] ([BleepingComputer, BigCommerce alerts merchants of data breach linked to Ribon apps (2026.9)](https://www.bleepingcomputer.com/news/security/bigcommerce-alerts-merchants-of-data-breach-linked-to-ribon-apps/))

## 3. Prevention Checkpoints

- **Third-party app permissions:** Reduce whether merchant apps need permission to read all customer records and inject scripts.
- **Abnormal app key use:** Block on the platform side and notify the store when an app key is used for bulk customer data queries.
- **Store scripts:** Catch new scripts attached to store pages with change alerts and CSP.

## References

- BleepingComputer, BigCommerce alerts merchants of data breach linked to Ribon apps (2026.9.21): https://www.bleepingcomputer.com/news/security/bigcommerce-alerts-merchants-of-data-breach-linked-to-ribon-apps/
- Privacy Guides, Data Breach Roundup (Sep 18 - 24, 2026) (2026.9.25): https://www.privacyguides.org/news/2026/09/25/data-breach-roundup-sep-18-24-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
