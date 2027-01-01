# [Incident Record] Tohan (bookstore site e-hon, Japan)

> Summary: About 3 million members' names, addresses, birth dates and passwords possibly leaked. Unauthorized access and export of member data, path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-TOHAN-EHON |
| Target | Tohan (bookstore site e-hon, Japan) |
| Category | Overseas |
| Occurred | 12.14 |
| Disclosed | 12.15 |
| Type | Data leak |
| Damage | About 3 million members' names, addresses, birth dates and passwords possibly leaked |
| Cause | Unauthorized access and export of member data, path under investigation |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Book distributor Tohan found traces that a third party accessed its e-hon bookstore site and exported member data. It suspended the site and first announced the incident on December 15. [Reported]
- Up to about 3 million members' names, addresses, phone numbers, birth dates, gender, emails and login passwords may be affected. The company reported to the privacy regulator and is investigating the cause. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Security NEXT, 「全国書店ネットワークe-hon」、会員情報流出の可能性 (2026.12)](https://www.security-next.com/194548))
- Where we looked: Security NEXT.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the cause is known, disable bulk member export and cap query volume.
- **Password reuse:** Watch login attempts closely, since reused passwords can feed credential stuffing at other services.

## References

- Security NEXT, 「全国書店ネットワークe-hon」、会員情報流出の可能性 (2026.12.22): https://www.security-next.com/194548
- Tohan notice (second report) (2026.12.18): https://www.tohan.jp/news/20261218_20093/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
