# [Incident Record] JustSystems (online store Just MyShop, Japan)

> Summary: Up to 1,485,216 members' names, birth dates, addresses and contacts viewable. Unauthorized outside access to the online store, method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-JUSTSYSTEMS-JUST-MYSHOP |
| Target | JustSystems (online store Just MyShop, Japan) |
| Category | Overseas |
| Occurred | 12.8 confirmed |
| Disclosed | 12.14 |
| Type | Data exposure |
| Damage | Up to 1,485,216 members' names, birth dates, addresses and contacts viewable |
| Cause | Unauthorized outside access to the online store, method undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Software maker JustSystems confirmed on December 8 that some member data of its online store could be viewed from outside, and announced it on December 14. [Reported]
- Up to 1,485,216 records with names, birth dates, addresses, phone numbers, emails, member type and company names are affected. The company said the data was not open to the general public. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([ScanNetSecurity, Just MyShop breached, up to 1,485,216 member records viewable (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/25/57161.html))
- Where we looked: ScanNetSecurity.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Call member lookup functions from outside to confirm they never answer without identity checks.
- **Keep access logs:** Retain lookup logs for at least a year so the exact records viewed can be identified.

## References

- ScanNetSecurity, Just MyShop breached, up to 1,485,216 member records viewable (2026.12.25): https://scan.netsecurity.ne.jp/article/2026/12/25/57161.html
- JustSystems notice (2026.12.14): https://www.justmyshop.com/top/info/info_2026121401.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
