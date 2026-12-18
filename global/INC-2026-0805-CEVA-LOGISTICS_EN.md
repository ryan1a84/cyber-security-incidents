# [Incident Record] European retailers via CEVA Logistics (bol, De Bijenkorf, Valve, etc.; Netherlands and others)

> Summary: Disruption at 8 European warehouses; order and customer information of multiple client companies exposed. Breach of the logistics company's order processing system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0805-CEVA-LOGISTICS |
| Target | European retailers via CEVA Logistics (bol, De Bijenkorf, Valve, etc.; Netherlands and others) |
| Category | Overseas |
| Occurred | 7.29–8.1 |
| Disclosed | 8.5 |
| Type | Supply chain |
| Damage | Disruption at 8 European warehouses; order and customer information of multiple client companies exposed |
| Cause | Breach of the logistics company's order processing system; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Systems of CEVA Logistics, a CMA CGM subsidiary, were breached from July 29 to August 1, disrupting operations at 8 European warehouses [Reported]. Client companies such as bol, De Bijenkorf and Valve separately announced order delays and customer information exposure [Official].

## 2. Attack Techniques

- bol said it was notified on August 1 and that two CEVA systems that processed orders for one fulfillment center (Veerweg) were breached. bol's own systems were not affected. [Official] ([bol, Security incident at a logistics warehousing partner of bol (2026.08)](https://partnerplatform.bol.com/en/nadp/security-incident-logistics-partner-of-bol))
- bol stopped data exchange with CEVA and suspended sales of that warehouse's inventory, only resuming in stages on August 20. [Official] ([bol, Security incident at a logistics warehousing partner of bol (2026.08)](https://partnerplatform.bol.com/en/nadp/security-incident-logistics-partner-of-bol))
- The attack period was July 29 to August 1, and Valve, bol, De Bijenkorf, ING, Ajax and Ace & Tate were reported as affected. [Reported] ([The Register, Cyberattack on logistics giant CEVA delivers customer data into the wrong hands (2026.08)](https://www.theregister.com/cyber-crime/2026/08/11/cyberattack-on-logistics-giant-ceva-delivers-customer-data-into-the-wrong-hands/5286229))
- The intrusion method and vulnerability type are undisclosed (no official explanation from CEVA).
- Where we looked: bol partner notice, The Register, BleepingComputer (Valve notice).

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review external access paths and accounts of logistics systems where orders from many shippers converge.
- **Shippers:** Reduce customer information passed to logistics companies to the items needed for delivery, and have a procedure to cut data exchange and switch to an alternate warehouse in an incident.

## References

- bol, Security incident at a logistics warehousing partner of bol (2026.08.05): https://partnerplatform.bol.com/en/nadp/security-incident-logistics-partner-of-bol
- The Register, Cyberattack on logistics giant CEVA delivers customer data into the wrong hands (2026.08.11): https://www.theregister.com/cyber-crime/2026/08/11/cyberattack-on-logistics-giant-ceva-delivers-customer-data-into-the-wrong-hands/5286229
- BleepingComputer, Valve notifies Steam hardware customers of a data breach (2026.08.10): https://www.bleepingcomputer.com/news/security/valve-notifies-steam-hardware-customers-of-a-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
