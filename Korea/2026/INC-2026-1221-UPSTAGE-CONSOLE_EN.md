# [Incident Record] Upstage (업스테이지) (Upstage Console developer portal)

> Summary: About 1% of Console users' email, payment history, last 4 card digits and expiry. The attacker reached internal systems through an internal operations site and read business logs.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-UPSTAGE-CONSOLE |
| Target | Upstage (업스테이지) (Upstage Console developer portal) |
| Category | Domestic |
| Occurred | 12.11 |
| Disclosed | 12.21 |
| Type | Intrusion via internal operations site |
| Damage | About 1% of Console users; email, payment history, last 4 card digits, card expiry |
| Cause | Internal systems reached through an internal operations site; payment data left in business logs |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.11: An unidentified hacker entered internal systems and viewed customer personal data without authorization. [Reported]
- 12.15: The company found that the hacker had reached internal systems through an internal operations site. [Reported]
- Between 12.15 and 12.20 (date not disclosed): Affected customers were notified. It reported to KISA and the PIPC. [Reported]
- 12.21: The breach became public through press reports. About 1% of users of the developer portal Upstage Console were affected; email, payment history, last 4 card digits and card expiry were exposed, plus affiliation and member ID for some. Resident ID numbers, passwords and CVCs were not included, the company said. [Reported]

## 2. Attack Techniques

- The hacker reached internal systems through an internal operations site. How the site was entered (flaw, account or other) was not disclosed. [Reported] ([ZDNet Korea, 업스테이지도 해킹 피해…고객 결제 내역·카드번호 일부 유출 (2026.12.21)](https://zdnet.co.kr/view/?no=20261221204251))
- Some data created during sign-up and payment was stored in internal business logs, and these logs were exposed. [Reported] ([ZDNet Korea, same article](https://zdnet.co.kr/view/?no=20261221204251))
- Where we looked: ZDNet Korea report. The company's notification text was not obtained.

## 3. Prevention Checkpoints

- **Operations site:** Keep internal operations sites behind the internal network or VPN, not reachable from outside, and require a second factor for admin login. (based on inferred path)
- **Logs:** Mask card data and email so they are not written to payment and sign-up logs, and delete logs after a set retention period.

## References

- ZDNet Korea (지디넷코리아), 업스테이지도 해킹 피해…고객 결제 내역·카드번호 일부 유출 (2026.12.21): https://zdnet.co.kr/view/?no=20261221204251

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
