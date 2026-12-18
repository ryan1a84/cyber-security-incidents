# [Incident Record] Bookoff Group Holdings (secondhand retail, Japan)

> Summary: Unauthorized access to a subsidiary's membership management system; concern over leak of up to 6.43 million records. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1009-BOOKOFF |
| Target | Bookoff Group Holdings (secondhand retail, Japan) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.9 |
| Type | Data leak |
| Damage | Concern over leak of addresses and password hashes of up to 6.43 million member records |
| Cause | Unauthorized access to a subsidiary's membership management system; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Bookoff Group Holdings disclosed unauthorized access to a subsidiary's membership management system [Official].
- Names, addresses, emails, phone numbers, member and point card numbers, and password hashes of up to about 6.43 million records may have leaked [Official].
- It said card information was not stored in the system, and reported to the Personal Information Protection Commission [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- It said the identified intrusion path was blocked but did not disclose what the path was. [Reported] ([MLex, Japanese secondhand retailer Bookoff reports potential leak of 6.43m records (2026.10.9)](https://www.mlex.com/mlex/articles/2536042))
- Where we looked: MLex and Impress Watch reports covering the company's announcement.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Include member systems run by subsidiaries in group security standards (patching, external exposure checks).
- **Password hashes:** Force password resets for affected accounts and warn against reuse on other services.

## References

- MLex, Japanese secondhand retailer Bookoff reports potential leak of 6.43m records (2026.10.9): https://www.mlex.com/mlex/articles/2536042
- Impress Watch, Data leaks that won't stop: Lawson, Skyticket, Daiichikosho and others (2026.10.9): https://www.watch.impress.co.jp/docs/news/2147072.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
