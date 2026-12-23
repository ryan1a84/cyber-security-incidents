# [Incident Record] SQIsoft (에스큐아이소프트) (Eligaorder, cafeteria and in-house cafe ordering and payment)

> Summary: Client companies' employee names, email, ID badge RFID numbers and some payment data; scale undisclosed. Data copied via an unauthorized admin account and kiosk remote access.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-SQISOFT-ELIGAORDER |
| Target | SQIsoft (에스큐아이소프트) (Eligaorder, cafeteria and in-house cafe ordering and payment) |
| Category | Domestic |
| Occurred | 12.17 |
| Disclosed | 12.21 |
| Type | Unauthorized access to admin system and kiosks |
| Damage | Employee names, email, ID badge RFID numbers, some payment data; scale undisclosed |
| Cause | Access via an unauthorized admin account; data copied via kiosk remote access |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.17: An external attacker began abnormal access to the Eligaorder admin system and kiosks. [Reported]
- 12.18 14:03: The company detected the incident and began its response. On 12.18–12.19 the attacker connected to kiosks remotely and copied stored personal data. [Reported]
- 12.21: The company notified affected users individually by email, and the incident was reported in the press the same day. It said it reported the intrusion to KISA and the leak to the PIPC (filing dates not disclosed). [Reported]
- Exposed items are email, Korean and English names, RFID card number (employee ID badge number) and affiliated company, plus for some users order and payment data (order number, payment amount, time and method, card issuer, first 6 card digits, approval number, payment barcode). Passwords, resident ID numbers, phone numbers and addresses were not included, the company said. The number of affected people and client companies was not disclosed. [Reported]

## 2. Attack Techniques

- The attacker entered the admin system with an admin account it had created without authorization and took employee integration data stored on the server. How it first got in to be able to create the admin account (method or flaw) was not disclosed. [Reported] ([NBN TV (내외경제TV), 에스큐아이소프트, 엘리가오더 개인정보 유출···임직원 정보 노출 (2026.12.21)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029465))
- It then used the kiosk remote access function to enter kiosks and copy personal data stored on them. The company said it disabled remote access and encrypted the data stored on kiosks, which suggests the data was stored in plain text. [Reported]·[Inferred] ([NBN TV, same article](https://www.nbntv.co.kr/news/articleView.html?idxno=4029465))
- Where we looked: NBN TV report, Dailysecu and Boannews article lists, web search. The notice text on the company website was not obtained.

## 3. Prevention Checkpoints

- **Admin accounts:** Require a second factor and approval to create admin accounts or change privileges, and alert immediately when a new admin account appears.
- **Kiosks:** Keep remote access off by default and open it only when needed, with allowed IPs and time windows. Do not keep employee ID badge numbers or payment data on kiosks, or encrypt them.
- **Secondary damage:** Client companies whose employee badge RFID numbers leaked should consider reissuing access cards and detecting cloned cards.

## References

- NBN TV (내외경제TV), 에스큐아이소프트, 엘리가오더 개인정보 유출···임직원 정보 노출 (2026.12.21): https://www.nbntv.co.kr/news/articleView.html?idxno=4029465

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
