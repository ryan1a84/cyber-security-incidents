# [Incident Record] Viking Line (passenger ferry operator, Finland)

> Summary: The outsourced processor handling duty-free pre-orders was breached, leaking some passengers' order and vehicle information.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0312-VIKING-LINE |
| Target | Viking Line (passenger ferry operator, Finland) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.12 |
| Type | Data leak |
| Damage | Order amounts and vehicle information of duty-free pre-order customers leaked |
| Cause | Breach of the pre-order service outsourced processor |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Finnish ferry operator Viking Line announced on March 12 that some passengers' data had been leaked [Official].
- Only duty-free pre-order information of customers travelling with vehicles is affected, and it was reported to the Finnish authorities [Official].

## 2. Attack Techniques

- The breach occurred at the outsourced processor handling duty-free pre-orders and bookings, and the company said it was investigating together with this processor and the authorities. [Official] ([TV4 (TT), Viking Line hit by data breach (2026.3)](https://www.tv4.se/artikel/tt-260312-vikingline1-0abc22cb/viking-line-drabbat-av-dataintrang))
- The leaked items are order amounts and the vehicle information linked to the orders, and it said it believes card information was not leaked. [Official] ([TV4 (TT), Viking Line hit by data breach (2026.3)](https://www.tv4.se/artikel/tt-260312-vikingline1-0abc22cb/viking-line-drabbat-av-dataintrang))
- An attacker called "bytetobreach" claimed to have taken vehicle registration and payment transaction records, but the company did not confirm this. [Claimed] ([teiss, Viking Line confirms data breach linked to third-party supplier (2026.3)](https://www.teiss.co.uk/news/viking-line-confirms-data-breach-linked-to-third-party-supplier-17210))

## 3. Prevention Checkpoints

- **Outsourced service access:** Review the permissions of accounts and API keys used by the pre-order outsourced processor, and their access logs, as a contract condition.
- **Reduce damage:** Reduce the customer data passed to the outsourced processor to the fields strictly needed for order processing.

## References

- TV4 (TT), Viking Line hit by data breach (2026.3.12): https://www.tv4.se/artikel/tt-260312-vikingline1-0abc22cb/viking-line-drabbat-av-dataintrang
- teiss, Viking Line confirms data breach linked to third-party supplier (2026.3): https://www.teiss.co.uk/news/viking-line-confirms-data-breach-linked-to-third-party-supplier-17210

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
