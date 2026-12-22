# [Incident Record] Babaground (바바그라운드) (travel platform Noneunbeop, 노는법)

> Summary: Members' name, contacts, address, CI/DI and bookings; some refund accounts and resident ID numbers. Admin account of an internet-reachable system taken over to enter the operations server.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1219-NONEUNBEOP |
| Target | Babaground (바바그라운드) (travel platform Noneunbeop, 노는법) |
| Category | Domestic |
| Occurred | 12.16 |
| Disclosed | 12.19 |
| Type | Admin account takeover |
| Damage | Members' name, contacts, address, CI/DI, bookings; some refund accounts and resident ID numbers; scale undisclosed |
| Cause | Admin account of an internet-reachable system taken over, then operations server entered |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.16 afternoon to 12.17 daytime: The attacker took over the admin account of a system reachable from outside, entered the operations server and viewed customer data. [Reported]
- 12.17 around 11:00: The company noticed. [Reported]
- 12.19: It announced the breach and reported to the PIPC and KISA. Affected: email, name, mobile, date of birth, gender, address, CI, DI, nickname, social login data, bookings and payments, inquiries; refund accounts for some customers; and resident ID numbers from some bookings in Apr–Sep 2025 (collected for travel insurance). Passwords and card numbers were not included, it said; the total scale was not disclosed. [Reported]

## 2. Attack Techniques

- The attacker took over the admin account of a system reachable from outside, then entered the operations server and viewed customer data. How the account was obtained was not disclosed. [Reported] ([Dailysecu, 여행 플랫폼 '노는법' 해킹…주민등록번호·환불계좌 등 개인정보 유출 (2026.12.21)](https://www.dailysecu.com/news/articleView.html?idxno=210409))
- Measures: blocking the attack path, revoking admin rights, replacing server security keys and logging out all members. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210409))
- Where we looked: Dailysecu report. The company's announcement itself was not obtained.

## 3. Prevention Checkpoints

- **Admin accounts:** Move internet-reachable admin systems behind the internal network or VPN and require a second factor for admin login.
- **Resident ID retention:** Delete resident ID numbers collected for travel insurance as soon as enrollment is done. Here data collected in 2025 was still kept.

## References

- Dailysecu (데일리시큐), 여행 플랫폼 '노는법' 해킹…주민등록번호·환불계좌 등 개인정보 유출 (2026.12.21): https://www.dailysecu.com/news/articleView.html?idxno=210409

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
