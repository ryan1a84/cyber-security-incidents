# [Incident Record] Loblaw (Canada's largest food and pharmacy retailer, Canada)

> Summary: Basic customer information leaked at Canada's largest retailer; all customer sessions forcibly terminated. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0312-LOBLAW |
| Target | Loblaw (Canada's largest food and pharmacy retailer, Canada) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.12 |
| Type | Data leak |
| Damage | Customer names, phone numbers and emails leaked; all customers forcibly logged out |
| Cause | Breach of part of a non-core IT network; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Loblaw notified customers of a data leak in the second week of March [Official]. It did not disclose the number of affected customers.
- It logged out all customers and advised them to change their passwords [Official].

## 2. Attack Techniques

- The company stated that it detected suspicious activity and found an intrusion in an "isolated, non-core part" of its IT network. [Official] ([BleepingComputer, Canadian retail giant Loblaw notifies customers of data breach (2026.3)](https://www.bleepingcomputer.com/news/security/canadian-retail-giant-loblaw-notifies-customers-of-data-breach/))
- It said the leaked items are names, phone numbers and emails, and that there is no evidence of card, health or password information being leaked. [Official] ([BleepingComputer, Canadian retail giant Loblaw notifies customers of data breach (2026.3)](https://www.bleepingcomputer.com/news/security/canadian-retail-giant-loblaw-notifies-customers-of-data-breach/))
- At the time of reporting, no group had claimed responsibility. [Reported] ([BleepingComputer, Canadian retail giant Loblaw notifies customers of data breach (2026.3)](https://www.bleepingcomputer.com/news/security/canadian-retail-giant-loblaw-notifies-customers-of-data-breach/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BleepingComputer report, Check Point weekly threat report of March 16.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Since customer information was in a "non-core" area, start by re-mapping the list of systems that customer information flows into.
- **Bulk session termination:** Maintain a procedure that can cut all customer sessions as soon as a breach is confirmed.

## References

- BleepingComputer, Canadian retail giant Loblaw notifies customers of data breach (2026.3.12): https://www.bleepingcomputer.com/news/security/canadian-retail-giant-loblaw-notifies-customers-of-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
