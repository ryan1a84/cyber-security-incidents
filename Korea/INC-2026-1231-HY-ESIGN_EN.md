# [Incident Record] hy (formerly Korea Yakult, internal e-signature system)

> Summary: About 24,000 staff and delivery managers: addresses, work contracts, encrypted passwords. Abnormal outside access to the e-signature system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-HY-ESIGN |
| Target | hy (formerly Korea Yakult, internal e-signature system) |
| Category | Domestic |
| Occurred | 11.14 |
| Disclosed | 12.31 |
| Type | Unauthorized access |
| Damage | About 24,000 staff and delivery managers: addresses, work contracts, encrypted passwords |
| Cause | Abnormal outside access to the e-signature system; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 11.14–11.15: There was abnormal outside access to the e-signature system. [Reported]
- Names, staff numbers and mobile numbers also leaked. [Reported]
- It became known through press reports on 12.31. People were notified and KISA was told. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. Reports do not say when the company learned of it. [Reported] ([Seoul Economic Daily, hy e-signature system data leak (2026.12.31)](https://www.sedaily.com/article/20133293))
- Where we looked: Seoul Economic Daily, a tracking site. No company notice was found.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check outside access paths and bulk contract views in the e-signature system.
- **Passwords:** Reset accounts that share the password with other internal systems.

## References

- Seoul Economic Daily, hy e-signature system data leak (2026.12.31): https://www.sedaily.com/article/20133293

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
