# [Incident Record] Pokémon Center UK and Germany online stores (via CEVA Logistics, UK and Germany)

> Summary: Breach of logistics outsourced processor CEVA leaked information of Pokémon Center UK and Germany order customers; some orders canceled.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0817-POKEMON-CENTER |
| Target | Pokémon Center UK and Germany online stores (via CEVA Logistics, UK and Germany) |
| Category | Overseas Game Company |
| Occurred | 7.30 |
| Disclosed | 8.17 |
| Type | Supply chain |
| Damage | UK and German customers' names, addresses, phone numbers, emails and order details; some orders canceled |
| Cause | Breach of logistics outsourced processor CEVA Logistics |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Pokémon Center informed customers that CEVA Logistics, which handles UK and German order deliveries, had been under cyberattack since July 30 [Official].
- European retailers including Valve (Steam hardware) and bol were also affected by the same CEVA incident [Reported].
- Some orders, including the 30th anniversary collection, were canceled, and the UK site announced delivery delays [Reported].

## 2. Attack Techniques

- CEVA was breached from July 29 to August 1, and the Pokémon Center notice gave July 30 as the start of the attack. [Reported] ([BleepingComputer, Pokémon Center customer info exposed, some orders canceled (2026.8)](https://www.bleepingcomputer.com/news/security/pokemon-center-data-breach-exposes-customer-info-cancels-some-orders/))
- Leaked items are names, postal addresses, phone numbers, emails and PokemonCenter.com order contents. CEVA said it could not access card information. [Official] ([BleepingComputer, Pokémon Center customer info exposed, some orders canceled (2026.8)](https://www.bleepingcomputer.com/news/security/pokemon-center-data-breach-exposes-customer-info-cancels-some-orders/))
- The CEVA intrusion path was not disclosed. [Reported] ([BleepingComputer, Pokémon Center customer info exposed, some orders canceled (2026.8)](https://www.bleepingcomputer.com/news/security/pokemon-center-data-breach-exposes-customer-info-cancels-some-orders/))

## 3. Prevention Checkpoints

- **Logistics outsourcing:** Give merchandise logistics providers only the customer information needed for delivery, and put an incident notification deadline for the outsourced processor in the contract.
- **Reducing damage:** Send customers of high-value orders, such as limited editions, a warning about phishing that impersonates delivery or refunds.

## References

- BleepingComputer, Pokémon Center data breach exposes customer info, cancels some orders (2026.8.17): https://www.bleepingcomputer.com/news/security/pokemon-center-data-breach-exposes-customer-info-cancels-some-orders/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
