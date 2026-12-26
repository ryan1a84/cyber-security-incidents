# [Incident Record] Benesse (education services such as Shinkenzemi, Japan)

> Summary: All individual and school digital services stopped, leak under investigation. Unauthorized access to some member sites, cause under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-BENESSE |
| Target | Benesse (education services such as Shinkenzemi, Japan) |
| Category | Overseas |
| Occurred | 12.24 |
| Disclosed | 12.24 |
| Type | Service outage |
| Damage | All individual and school digital services stopped, leak under investigation |
| Cause | Unauthorized access to some member sites, cause under investigation |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Benesse detected unauthorized access on some member sites on December 24 and said at 11 pm that night that it had stopped all individual and school digital services. [Official]
- The stop is precautionary. Whether personal data leaked and the detailed cause are still being investigated. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([Benesse, notice on suspending digital services for safety checks (2026.12)](https://faq.benesse.co.jp/info_and_news/show/1850?site_domain=sho))
- Where we looked: Benesse notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Once findings are out, check login and lookup logs of the affected member sites first.
- **Separate shutdown:** Split the setup so school services can stay up when one member site has a problem.

## References

- Benesse, notice on suspending digital services for safety checks (2026.12.24): https://faq.benesse.co.jp/info_and_news/show/1850?site_domain=sho

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
