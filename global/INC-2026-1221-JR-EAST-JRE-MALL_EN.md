# [Incident Record] JR East (JRE MALL online shop, separate from Eki-net, Japan)

> Summary: Up to 150,268 members and 234,035 orders. JRE MALL accessed and used to reach ID server, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-JR-EAST-JRE-MALL |
| Target | JR East (JRE MALL online shop, separate from Eki-net, Japan) |
| Category | Overseas |
| Occurred | 12.18 detected |
| Disclosed | 12.21 |
| Type | Data leak |
| Damage | Up to 150,268 members and 234,035 orders |
| Cause | JRE MALL accessed and used to reach ID server, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- JR East confirmed unauthorized access to its JRE MALL online shop on December 18 and announced it on the 21st. The shopping service was suspended. [Reported]
- It covers login IDs, names, addresses, phone numbers, emails, delivery addresses and purchases of up to 150,268 members, and up to 234,035 orders. No leak of card data or passwords has been confirmed. [Reported]

## 2. Attack Techniques

- The attacker also reached the shared member ID server through JRE MALL and took 423 JRE IDs. [Reported] ([Netshop Tantosha Forum, JRE MALL breached, data on up to 150,000 customers may have leaked (2026.12)](https://netshop.impress.co.jp/n/2026/12/22/17245))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([Netshop Tantosha Forum, JRE MALL breached, data on up to 150,000 customers may have leaked (2026.12)](https://netshop.impress.co.jp/n/2026/12/22/17245))
- Where we looked: Netshop Tantosha Forum, ITmedia, NHK.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Once the cause is known, check authentication where the shop calls the member ID server first.
- **Service isolation:** Narrow permissions so a breached shop can look up only the single record it needs from the shared ID server.

## References

- Netshop Tantosha Forum, JRE MALL breached, data on up to 150,000 customers may have leaked (2026.12.22): https://netshop.impress.co.jp/n/2026/12/22/17245

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
