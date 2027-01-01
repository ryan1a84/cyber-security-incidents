# [Incident Record] Daimaru Matsuzakaya (shared member ID, Japan)

> Summary: Details of 199 IDs, up to 571,999 records of premium customer site. Unauthorized access to member ID and linked services, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-DAIMARU-MATSUZAKAYA-ID |
| Target | Daimaru Matsuzakaya (shared member ID, Japan) |
| Category | Overseas |
| Occurred | 12.16-12.17 |
| Disclosed | 12.24 |
| Type | Data leak |
| Damage | Details of 199 IDs, up to 571,999 records of premium customer site |
| Cause | Unauthorized access to member ID and linked services, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- From the night of December 16 into the 17th, the member ID, app, online store, cosmetics site and premium customer site were accessed, and services were stopped from the 18th. [Reported]
- For 199 accounts, names, addresses, orders and the first four card digits may have been viewed. On the premium site, up to 571,999 emails, IDs or point card numbers may have been viewed. [Reported]
- In November, 882,519 records had also leaked through the online store's address book download function. [Reported]

## 2. Attack Techniques

- Several services linked by one member ID were affected together. [Reported] ([WWDJAPAN, Unauthorized access to Daimaru Matsuzakaya ID (2026.12)](https://www.wwdjapan.com/articles/2583105))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([WWDJAPAN, Unauthorized access to Daimaru Matsuzakaya ID (2026.12)](https://www.wwdjapan.com/articles/2583105))
- Where we looked: WWDJAPAN.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Once the cause is known, check authorization on APIs between the shared ID and each service first.
- **Recheck:** After the November incident, reassess every service on the same ID, not just the one function.

## References

- WWDJAPAN, Unauthorized access to Daimaru Matsuzakaya ID (2026.12.24): https://www.wwdjapan.com/articles/2583105

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
