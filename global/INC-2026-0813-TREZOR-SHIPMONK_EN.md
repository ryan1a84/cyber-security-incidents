# [Incident Record] Trezor (hardware wallet, via logistics company ShipMonk, Czech Republic)

> Summary: Logistics outsourced processor ShipMonk breached through a Metabase vulnerability, leaking shipping information of 13,700 Trezor customers.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0813-TREZOR-SHIPMONK |
| Target | Trezor (hardware wallet, via logistics company ShipMonk, Czech Republic) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 8.13 |
| Type | Supply chain |
| Damage | Names, email addresses, phone numbers and shipping addresses of about 13,700 customers |
| Cause | Exploitation of a Metabase vulnerability at logistics company ShipMonk |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Trezor announced the breach of its logistics outsourced processor ShipMonk in a blog post on August 13. It said its own systems and wallet devices were safe [Official].
- Among customers who ordered between May 10 and August 8, 11,742 had all items exposed and 1,947 had some items exposed; they are customers in the US, UK, Sweden, Colombia, Brazil, Italy and Portugal [Official].
- Framework customer data was also stolen through the same Metabase path [Reported].

## 2. Attack Techniques

- ShipMonk notified Trezor on August 10 that there had been unauthorized access to a system containing customer data. [Official] ([BleepingComputer, Trezor discloses breach of about 14,000 customers (2026.8)](https://www.bleepingcomputer.com/news/security/trezor-discloses-data-breach-affecting-nearly-14-000-customers/))
- According to ShipMonk's notice, the attacker exploited a vulnerability in the external analytics platform Metabase, and Metabase notified ShipMonk on August 6 and then patched it. [Reported] ([BleepingComputer, Trezor discloses breach of about 14,000 customers (2026.8)](https://www.bleepingcomputer.com/news/security/trezor-discloses-data-breach-affecting-nearly-14-000-customers/))
- ShipMonk received an extortion email from ShinyHunters. [Reported] ([BleepingComputer, Trezor discloses breach of about 14,000 customers (2026.8)](https://www.bleepingcomputer.com/news/security/trezor-discloses-data-breach-affecting-nearly-14-000-customers/))

## 3. Prevention Checkpoints

- **Logistics outsourcing:** Specify by contract that customer data handed to shipping outsourced processors is kept only for the period needed to process orders.
- **Reducing damage:** When addresses and contact details of crypto wallet customers leak, immediately send warnings about physical threats and phishing.

## References

- BleepingComputer, Trezor discloses data breach affecting nearly 14,000 customers (2026.8.13): https://www.bleepingcomputer.com/news/security/trezor-discloses-data-breach-affecting-nearly-14-000-customers/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
