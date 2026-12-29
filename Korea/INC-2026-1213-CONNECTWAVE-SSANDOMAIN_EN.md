# [Incident Record] ConnectWave (커넥트웨이브) (SsanDomain domain registrar)

> Summary: Some members’ names, contacts, addresses, hashed passwords, CI and more (10 items); scale undisclosed. Illegal outside access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1213-CONNECTWAVE-SSANDOMAIN |
| Target | ConnectWave (커넥트웨이브) (SsanDomain domain registrar) |
| Category | Domestic |
| Occurred | 12.13 |
| Disclosed | 12.13 |
| Type | Unauthorized access |
| Damage | Some members’ names, contacts, addresses, hashed passwords, CI and more (10 items); scale undisclosed |
| Cause | Illegal outside access; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.13: The intrusion was detected, blocked and reported. [Reported]
- 12.28: The investigation confirmed a member data leak and a notice was posted. [Reported]
- Business registration numbers and encrypted refund accounts of former members are included. [Reported]
- It is the company’s third notice after Danawa (INC-2026-1126-DANAWA) and MakeShop (INC-2026-1215-CONNECTWAVE-MAKESHOP). [Reported]

## 2. Attack Techniques

- The method and flaw type are undisclosed. The date matches the MakeShop intrusion (12.13), but a link is not stated. [Reported] ([Naeoe Gyeongje TV, ConnectWave’s SsanDomain also leaked (2026.12.28)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029834))
- Where we looked: Naeoe Gyeongje TV (citing the company notice).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check accounts, servers and admin networks shared across sister services first.
- **Domain owners:** Change the management password and turn on transfer lock.

## References

- Naeoe Gyeongje TV, ConnectWave’s SsanDomain also leaked (2026.12.28): https://www.nbntv.co.kr/news/articleView.html?idxno=4029834

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
