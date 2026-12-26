# [Incident Record] Suntory Holdings (beverages and spirits, Japan)

> Summary: Shipments paused, ~3,000 drivers leaked, ~134,000 more possible. Unauthorized access to servers incl. shipping system, method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-SUNTORY-HOLDINGS |
| Target | Suntory Holdings (beverages and spirits, Japan) |
| Category | Overseas |
| Occurred | 12.10 detected |
| Disclosed | 12.11 |
| Type | Data leak |
| Damage | Shipments paused, ~3,000 drivers leaked, ~134,000 more possible |
| Cause | Unauthorized access to servers incl. shipping system, method undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Suntory detected unauthorized access to servers including its shipment management system on December 10 and cut external access. Alcohol and soft drink shipments stopped on the 11th and resumed on the 12th with a replacement system. [Official]
- On December 23 it said the names, companies and phone numbers of about 3,000 drivers at carriers used by Suntory Logistics had leaked. [Official]
- Data on about 31,000 employees of 37 Japanese group companies (as of September 2021), about 102,000 of their family members and about 900 Dynac employees may also have leaked. [Official]

## 2. Attack Techniques

- The company says it has identified the intrusion route but has not described it. [Official] ([Suntory, notice on personal data leak from unauthorized access (2026.12)](https://www.suntory.co.jp/note/detail/261223_008220.html))
- The intrusion method and vulnerability type are undisclosed. [Official] ([Suntory, notice on personal data leak from unauthorized access (2026.12)](https://www.suntory.co.jp/note/detail/261223_008220.html))
- Where we looked: Suntory notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Once the route is public, check first why one intrusion could reach both the shipping system and HR data.
- **Old HR copies:** Find and delete leftover copies such as the 2021 and 2022 employee and family lists.
- **Shipping fallback:** Prepare and rehearse a fallback for shipping when the main system is down.

## References

- Suntory, notice on personal data leak from unauthorized access (2026.12.23): https://www.suntory.co.jp/note/detail/261223_008220.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
