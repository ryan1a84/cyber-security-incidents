# [Incident Record] Fleetune (플릿튠) (delivery routing and transport management)

> Summary: Contacts of members, drivers and recipients, addresses and door entry codes; scale undisclosed. Lookup function called abnormally to download data; flaw type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-FLEETUNE |
| Target | Fleetune (플릿튠) (delivery routing and transport management) |
| Category | Domestic |
| Occurred | 12.24 |
| Disclosed | 12.24 |
| Type | Abuse of a lookup function |
| Damage | Contacts of members, drivers and recipients, addresses and door entry codes; scale undisclosed |
| Cause | Lookup function called abnormally to download data; flaw type undisclosed |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.24 14:52 to 15:34: An outsider downloaded data for 42 minutes. [Official]
- Member data covers ID, name, phone, email and company. Paying members' payment and top-up history is included. [Official]
- For some drivers, mobile numbers and locations at delivery time leaked. [Official]
- For some recipients, addresses, door entry codes and delivery notes leaked, and for some also personal customs codes. [Reported]
- The company said passwords did not leak and it does not collect resident or card numbers. It reported to KISA and the PIPC. [Official]
- Knock-on damage: Addresses, names, ordered items, delivery notes and door entry details of customers of baby food firm Foodcare leaked. They had stayed in delivery app error logs from 2025.2.4 to 2026.8.25; the scale is undisclosed. [Reported]

## 2. Attack Techniques

- An outsider called the system's lookup function abnormally and downloaded data. [Official] ([Fleetune, leak notice (2026.12.24)](https://www.fleetune.com/notice))
- The lookup requests likely did not check user or tenant permission. The company did not name the flaw type. [Inferred] ([NBN TV, Fleetune member and driver data leaked in 42 minutes (2026.12.27)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029750))
- Where we looked: Fleetune notice, NBN TV.

## 3. Prevention Checkpoints

- **Lookup API:** Check tenant and user permission on the server for every request and block bulk lookups. (based on inferred path)
- **Door entry codes:** Delete them once delivery ends and show them only on the delivery day.
- **Error logs:** Mask addresses and entry codes in app error logs and keep them only briefly.
- **Shippers:** Set a retention period for recipient data handed to the TMS in the contract.

## References

- Fleetune, leak notice (2026.12.24): https://www.fleetune.com/notice
- NBN TV, Fleetune member and driver data leaked in 42 minutes (2026.12.27): https://www.nbntv.co.kr/news/articleView.html?idxno=4029750
- Daily Secu, Foodcare customer data leaked in the Fleetune hack (2026.12.27): https://www.dailysecu.com/news/articleView.html?idxno=210526

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
