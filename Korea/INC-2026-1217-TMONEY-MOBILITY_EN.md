# [Incident Record] T-money Mobility (티머니모빌리티) (PG admin web)

> Summary: 86,734 payment records, including card numbers and mobile numbers. Illegal login to PG admin web via abnormal calls, method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-TMONEY-MOBILITY |
| Target | T-money Mobility (PG admin web) |
| Category | Domestic |
| Occurred | Detected 12.14 |
| Disclosed | 12.17 |
| Type | Abnormal system calls |
| Damage | 86,734 payment records, including card numbers and mobile numbers |
| Cause | Illegal login to PG admin web via abnormal calls, method undisclosed |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.14: Around 7 p.m., detected a breach of the PG admin web used for payment history lookup and settlement. [Reported]
- 12.17: Announced the leak of 86,734 customer payment records (62,659 excluding duplicates), 256 merchant records, and 180 employee records. Included orderer name, card number, mobile number, payment amount, approval number, etc. [Reported]
- 12.17: Of 62,645 card numbers, 55,177 are virtual card numbers and 7,468 are encrypted physical card numbers. It explained that the decryption key was not leaked. [Reported]

### Downstream/chain impact and follow-up notices

- 12.21: Seoul City's Baro Green Payment (바로녹색결제; auto-payment for public parking and toll roads), which uses Tmoney Mobility as its payment gateway, also announced that 252 payment records leaked (card number with middle 8 digits masked, amount, card company, approval date, order number, Seoul City business number and name). The number of users was not disclosed; Seoul said its own systems were not breached and the decryption key did not leak. [Reported]

## 2. Attack Techniques

- It said an illegal login occurred through abnormal system calls from outside. The time of initial intrusion, method, and exploited vulnerability were not disclosed. [Reported] ([Dailysecu (데일리시큐), T-money Mobility hacked too… 86,734 payment records, merchant and employee data leaked (2026.12.17)](https://www.dailysecu.com/news/articleView.html?idxno=210315))
- The company blocked the access path, halted operation of the system, and reported to the FSS, KISA, and PIPC. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210315))
- Where we looked: Dailysecu report, Boannews (보안뉴스) December list.

## 3. Prevention Checkpoints

- **PG admin web:** Open the settlement admin screen only from the internal network/VPN, and verify login API calls on the server. (based on inferred path)
- **Bulk lookup detection:** Set alerts on bulk payment history lookups/downloads by administrator accounts.
- **Card number storage:** Mask physical card numbers on the settlement screen.

## References

- Dailysecu, T-money Mobility hacked too… 86,734 payment records, merchant and employee data leaked (2026.12.17): https://www.dailysecu.com/news/articleView.html?idxno=210315
- Dailysecu (데일리시큐), Tmoney Mobility hack fallout… Seoul Baro Green Payment payment data leaked (2026.12.21): https://www.dailysecu.com/news/articleView.html?idxno=210404

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
