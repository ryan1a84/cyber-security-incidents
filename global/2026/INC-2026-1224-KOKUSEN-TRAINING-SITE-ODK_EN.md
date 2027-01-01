# [Incident Record] National Consumer Affairs Center of Japan training site (vendor ODK Solutions, Japan)

> Summary: Data of up to 7,238 trainees possibly leaked; site closed. Third-party intrusion into a vendor-managed site, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-KOKUSEN-TRAINING-SITE-ODK |
| Target | National Consumer Affairs Center of Japan training site (vendor ODK Solutions, Japan) |
| Category | Overseas |
| Occurred | 12.23 confirmed |
| Disclosed | 12.24 |
| Type | Data leak |
| Damage | Data of up to 7,238 trainees possibly leaked; site closed |
| Cause | Third-party intrusion into a vendor-managed site, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The center said the site it uses for training sign-up and online classes was breached and trainee data may have leaked. Up to 7,238 people are affected, a figure that may change. [Official]
- ODK Solutions, which manages the site, reported it on December 23 and closed the site and blocked the intrusion route the same day. The data items are still being confirmed. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([National Consumer Affairs Center, notice on unauthorized access to the training site (preliminary) (2026.12)](https://www.kokusen.go.jp/hello/data/kk-20261224.html))
- Where we looked: National Consumer Affairs Center notice. The ODK Solutions disclosure could not be opened.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the route is published, also check access logs of other sites run by the same vendor.
- **Minimize trainee records:** Move or delete trainee data from the sign-up site after a set period once training ends.

## References

- National Consumer Affairs Center, notice on unauthorized access to the training site (preliminary) (2026.12.24): https://www.kokusen.go.jp/hello/data/kk-20261224.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
