# [Incident Record] CyberStep (사이버스텝) (Toreba, Japan)

> Summary: 31,730 records. Logistics outsourced processor breached; data remained after the outsourcing ended.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1126-CYBERSTEP-TOREBA |
| Target | CyberStep (Toreba, Japan) |
| Category | Overseas Game Company |
| Occurred | 11.8 |
| Disclosed | 11.26 |
| Type | - |
| Damage | 31,730 records |
| Cause | Logistics outsourced processor breached; data remained after the outsourcing ended |
| Impact Scale | - |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Toreba: logistics company OPENLOGI. Shipping data remained intact four years after the outsourcing ended.

## 2. Attack Techniques

- Unauthorized access to the OPENLOGI system occurred on November 8–9, and the path was blocked on November 9. [Official] ([SmartScope, Summary of OPENLOGI unauthorized access (2026.12.1)](https://smartscope.blog/blog/openlogi-unauthorized-access-leaks-recipient-names-addresses-phone-2026/))
- In the second report on November 17, the scope expanded to include exfiltration of shipment data from 2017.10–2024.11. [Official] ([GameBusiness.jp, Toreba leaks 31,730 records (2026.11.27)](https://www.gamebusiness.jp/article/2026/11/27/28887.html))
- The Toreba data was from shipments during the outsourcing period (2019.8–2020.8) and remained even after the contract ended. [Official] ([GameBusiness.jp, Toreba leaks 31,730 records (2026.11.27)](https://www.gamebusiness.jp/article/2026/11/27/28887.html))
- In the third report on December 1, exfiltration of shipper accounts and the delivery address master was also confirmed, and the company said it was not a new intrusion. [Official] ([LOGISTICS TODAY, OPENLOGI additional investigation results (2026.12.2)](https://www.logi-today.com/1027766))
- OPENLOGI did not disclose the intrusion method, mentioning only stronger access control and monitoring. [Reported] ([LOGISTICS TODAY, OPENLOGI additional investigation results (2026.12.2)](https://www.logi-today.com/1027766))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the logistics outsourced processor's shipper accounts and external access paths.
- **Data after outsourcing ends:** When logistics outsourcing ends, obtain a certificate of destruction for the shipping data.

## References

- GameBusiness.jp, Toreba leaks 31,730 records (2026.11.27): https://www.gamebusiness.jp/article/2026/11/27/28887.html
- SmartScope, Summary of OPENLOGI unauthorized access (2026.12.1): https://smartscope.blog/blog/openlogi-unauthorized-access-leaks-recipient-names-addresses-phone-2026/
- LOGISTICS TODAY, OPENLOGI additional investigation results (2026.12.2): https://www.logi-today.com/1027766

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
