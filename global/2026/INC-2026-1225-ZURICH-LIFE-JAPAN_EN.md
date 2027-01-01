# [Incident Record] Zurich Life Japan (customer and agency portals, Japan)

> Summary: Up to 1.5 million records: policy numbers, names, birth dates, addresses. Unauthorized access to customer page and agency system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-ZURICH-LIFE-JAPAN |
| Target | Zurich Life Japan (customer and agency portals, Japan) |
| Category | Overseas |
| Occurred | 12.21-12.22 |
| Disclosed | 12.25 |
| Type | Data leak |
| Damage | Up to 1.5 million records: policy numbers, names, birth dates, addresses |
| Cause | Unauthorized access to customer page and agency system, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The system was accessed from 19:00 on December 21 to 15:00 on December 22. The company detected it on the 22nd and announced it on the 25th. [Reported]
- Up to 1.5 million records cover policy numbers, names, birth dates, phone numbers, addresses and emails of policyholders, applicants, enquirers and agents. Bank, card, My Number and health data are not included. [Reported]
- The Z-Life customer portal and Z-Navi agency system were stopped, and requests are handled by phone. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Techno Edge, up to 1.5 million customer records leaked at Zurich Life (Japanese) (2026.12)](https://www.techno-edge.net/article/2026/12/25/6163.html))
- Where we looked: Techno Edge.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Once the path is known, check lookup APIs shared by the customer and agency portals first.
- **Bulk query alerts:** Alert on query volume per account and session so that 20 hours of access is not missed.

## References

- Techno Edge, up to 1.5 million customer records leaked at Zurich Life (Japanese) (2026.12.25): https://www.techno-edge.net/article/2026/12/25/6163.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
