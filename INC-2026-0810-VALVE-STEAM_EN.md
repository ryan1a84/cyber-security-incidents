# [Incident Record] Valve (Steam hardware buyers in Europe, US)

> Summary: Names, addresses and contact details of Steam hardware buyers in Europe exposed. Server of shipping outsourced processor CEVA Logistics breached.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0810-VALVE-STEAM |
| Target | Valve (Steam hardware buyers in Europe, US) |
| Category | Overseas Game Company |
| Occurred | 7.29~8.1 |
| Disclosed | 8.10 |
| Type | Supply chain |
| Damage | Names, addresses and contact details of Steam hardware buyers in Europe exposed |
| Cause | Server of shipping outsourced processor CEVA Logistics breached |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Valve notified buyers of Steam hardware (Steam Deck, etc.) in Europe that their information may have been exposed due to a breach at shipping outsourced processor CEVA Logistics [Official]. It said payment information, passwords and Steam Guard were not affected, and did not disclose the number of people affected.

## 2. Attack Techniques

- The attacker accessed CEVA servers from July 29 to August 1, and Valve learned of the possible breach on August 7. [Official] ([BleepingComputer, Valve notifies Steam hardware customers of a data breach (2026.08)](https://www.bleepingcomputer.com/news/security/valve-notifies-steam-hardware-customers-of-a-data-breach/))
- CEVA receives shipping information from Valve and keeps it for up to 90 days after the order; the exposed items are name, address, phone, email, and type and price of the product ordered. [Official] ([BleepingComputer, Valve notifies Steam hardware customers of a data breach (2026.08)](https://www.bleepingcomputer.com/news/security/valve-notifies-steam-hardware-customers-of-a-data-breach/))
- Valve reported to data protection authorities in each country and warned of phishing impersonating Steam, Valve and couriers. [Official] ([BleepingComputer, Valve notifies Steam hardware customers of a data breach (2026.08)](https://www.bleepingcomputer.com/news/security/valve-notifies-steam-hardware-customers-of-a-data-breach/))
- European retailers such as bol and De Bijenkorf were also affected by the same CEVA breach. [Reported] ([The Register, Cyberattack on logistics giant CEVA delivers customer data into the wrong hands (2026.08)](https://www.theregister.com/cyber-crime/2026/08/11/cyberattack-on-logistics-giant-ceva-delivers-customer-data-into-the-wrong-hands/5286229))

## 3. Prevention Checkpoints

- **Shipping outsourced processor:** Reduce the order data fields passed to the logistics company and the retention period (90 days), and confirm deletion after delivery by contract.
- **Impersonation response:** Issue warnings about Steam/courier impersonation phishing targeting hardware buyers early, and set a single official notice channel.

## References

- BleepingComputer, Valve notifies Steam hardware customers of a data breach (2026.08.10): https://www.bleepingcomputer.com/news/security/valve-notifies-steam-hardware-customers-of-a-data-breach/
- The Register, Cyberattack on logistics giant CEVA delivers customer data into the wrong hands (2026.08.11): https://www.theregister.com/cyber-crime/2026/08/11/cyberattack-on-logistics-giant-ceva-delivers-customer-data-into-the-wrong-hands/5286229

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
