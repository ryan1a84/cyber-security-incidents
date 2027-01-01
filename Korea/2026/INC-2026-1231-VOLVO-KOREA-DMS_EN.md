# [Incident Record] Volvo Car Korea (볼보자동차코리아) (dealer management system)

> Summary: Some customers: names, emails, phones, gender, birth dates possibly leaked; scale under investigation. Unauthorized outside access to the dealer management system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-VOLVO-KOREA-DMS |
| Target | Volvo Car Korea (볼보자동차코리아) (dealer management system) |
| Category | Domestic |
| Occurred | 12.30 |
| Disclosed | 12.31 |
| Type | Unauthorized access |
| Damage | Some customers: names, emails, phones, gender, birth dates possibly leaked; scale under investigation |
| Cause | Unauthorized outside access to the dealer management system; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.30: The suspected time of the leak. [Reported]
- 12.31: Customers were texted about a possible leak. The access path was blocked and the cause is under investigation. [Reported]
- The DMS is where the importer and its dealers jointly manage customer and sales data. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Money Today, Volvo Car Korea hacked (2026.12.31)](https://www.mt.co.kr/industry/2026/12/31/2026123119480969084))
- Where we looked: Money Today, a tracking site.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review recent bulk lookups by dealer and integration accounts.
- **Dealer network:** Limit each dealer to its own customers.

## References

- Money Today, Volvo Car Korea hacked (2026.12.31): https://www.mt.co.kr/industry/2026/12/31/2026123119480969084

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
