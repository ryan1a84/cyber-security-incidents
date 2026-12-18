# [Incident Record] Framework (Laptop Maker, via Metabase, USA)

> Summary: BI vendor Metabase's cloud was breached with a zero-day, leaking contact details of all Framework customers.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0806-FRAMEWORK-METABASE |
| Target | Framework (Laptop Maker, via Metabase, USA) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 8.6 |
| Type | Supply chain |
| Damage | Names, emails, phone numbers and addresses of all customers |
| Cause | Exploitation of a zero-day in BI vendor Metabase's cloud |
| Impact Scale | Large |
| Attack Cost | High |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Framework, known for repairable laptops, notified "all customers" of a breach on August 6 [Official].
- The cause was an upstream attack on BI (business intelligence) vendor Metabase; logistics company ShipMonk (a Trezor vendor) was also hit through the same path [Reported].
- Payment information was not included, and the number of affected customers was not disclosed [Official].

## 2. Attack Techniques

- Metabase said it was hacked through an unknown security flaw, i.e., a zero-day. [Reported] ([TechCrunch, Framework notifies all customers of breach (2026.8)](https://techcrunch.com/2026/08/07/computer-maker-framework-notifies-all-customers-of-a-data-breach/))
- Using this flaw, the attacker accessed customer DBs in the Metabase cloud and also got into Framework's cloud instance. [Reported] ([TechCrunch, Framework notifies all customers of breach (2026.8)](https://techcrunch.com/2026/08/07/computer-maker-framework-notifies-all-customers-of-a-data-breach/))
- Leaked items are customer names, emails, phone numbers and addresses. [Official] ([TechCrunch, Framework notifies all customers of breach (2026.8)](https://techcrunch.com/2026/08/07/computer-maker-framework-notifies-all-customers-of-a-data-breach/))

## 3. Prevention Checkpoints

- **BI and analytics SaaS:** Limit production DB accounts connected to external BI tools to reading only the needed tables, and pass customer contact details pseudonymized.
- **Catching it earlier:** Add bulk queries and exports by BI integration accounts to detection rules.
- **Reducing damage:** When notified of an outsourced processor incident, immediately revoke and reissue connection credentials.

## References

- TechCrunch, Computer maker Framework notifies all customers of a data breach (2026.8.7): https://techcrunch.com/2026/08/07/computer-maker-framework-notifies-all-customers-of-a-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
