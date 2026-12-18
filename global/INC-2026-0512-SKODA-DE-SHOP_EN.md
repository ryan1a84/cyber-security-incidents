# [Incident Record] Škoda German importer's online shop (Germany)

> Summary: Customer contact details, orders and password hashes leaked; scale undisclosed. Vulnerability in the shop software.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0512-SKODA-DE-SHOP |
| Target | Škoda German importer's online shop (Germany) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 5.12 |
| Type | Data leak |
| Damage | Customer names, addresses, contact details, order information and password hashes |
| Cause | Exploitation of a vulnerability in standard shop software |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On May 12 Škoda announced the hacking of the merchandise online shop (shop.skoda-auto.de) run by its German importer [Official]. It said other systems such as the Škoda Connect portal were not affected [Official].

## 2. Attack Techniques

- The company said the attacker exploited a vulnerability in standard software used by the online shop, and that the vulnerability was later fixed. [Official] ([BleepingComputer, Skoda warns of customer data breach after online shop hack (2026.05.12)](https://www.bleepingcomputer.com/news/security/skoda-warns-of-customer-data-breach-after-online-shop-hack/))
- It did not say which product or vulnerability. [Reported] ([BleepingComputer, Skoda warns of customer data breach after online shop hack (2026.05.12)](https://www.bleepingcomputer.com/news/security/skoda-warns-of-customer-data-breach-after-online-shop-hack/))
- Leaked items were name, address, email, phone number, order information, and login email and password hash. [Official] ([BleepingComputer, Skoda warns of customer data breach after online shop hack (2026.05.12)](https://www.bleepingcomputer.com/news/security/skoda-warns-of-customer-data-breach-after-online-shop-hack/))
- The company said full card data was not included because it was not stored in the shop. [Official] ([BleepingComputer, Skoda warns of customer data breach after online shop hack (2026.05.12)](https://www.bleepingcomputer.com/news/security/skoda-warns-of-customer-data-breach-after-online-shop-hack/))

## 3. Prevention Checkpoints

- **Commercial shop solutions:** Get patch status reports to headquarters standards even for shops run by importers and dealers.
- **Password hash leak preparedness:** Use strong hashes (bcrypt, Argon2), and reset all customer passwords in case of a leak.

## References

- BleepingComputer, Skoda warns of customer data breach after online shop hack (2026.05.12): https://www.bleepingcomputer.com/news/security/skoda-warns-of-customer-data-breach-after-online-shop-hack/
- Privacy Guides, Data Breach Roundup (May 8 - 14, 2026) (2026.05.16): https://www.privacyguides.org/news/2026/05/16/data-breach-roundup-may-8-14-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
