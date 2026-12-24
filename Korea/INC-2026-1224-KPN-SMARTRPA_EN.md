# [Incident Record] Korea Payment Networks (한국결제네트웍스) (merchant system SmartRPA, SNUH)

> Summary: Patient numbers and masked card numbers of some SNUH payers; 2014 card numbers and expiry dates. Outside access to the merchant system SmartRPA; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-KPN-SMARTRPA |
| Target | Korea Payment Networks (한국결제네트웍스) (merchant system SmartRPA, SNUH) |
| Category | Domestic |
| Occurred | 12.12 |
| Disclosed | 12.24 |
| Type | Unauthorized access |
| Damage | Patient numbers and masked card numbers of some SNUH payers; 2014 card numbers and expiry dates |
| Cause | Outside access to the merchant system SmartRPA; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.12 about 06:58: An outsider accessed SmartRPA. [Reported]
- 12.23 about 14:20: Seoul National University Hospital was told, 11 days later. [Reported]
- Knock-on damage: Seoul National University Hospital, some payers from January–March and August. It posted a notice on 12.24. CVC and medical data were not included. [Reported]
- The date and product name match the KOCES SmartRPA breach (INC-2026-1217-KOCES-SMARTRPA). Whether it was the same attack is not confirmed. [Inferred]

## 2. Attack Techniques

- SmartRPA was accessed without authorization. The method is undisclosed. [Reported] ([Dailysecu, SNUH patient data leaked; Busan metro app also breached (2026.12.25)](https://www.dailysecu.com/news/articleView.html?idxno=210490))
- The company stopped the web service and blocked outside access. [Reported] ([Money Today, SNUH apologizes for patient card data leak (2026.12.24)](https://www.mt.co.kr/thebio/2026/12/24/2026122421173813975))
- Where we looked: Dailysecu, Money Today. The company notice did not open (a private tracker lists a 12.21 notice and 354,537 records).

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check SmartRPA admin accounts and outside access routes.
- **Old records:** Card numbers from 2014 remained. Delete data past its retention period.
- **Hospitals and merchants:** Check whether your payment vendor uses the same product.

## References

- Dailysecu, SNUH patient data leaked; Busan metro app also breached (2026.12.25): https://www.dailysecu.com/news/articleView.html?idxno=210490
- Money Today, SNUH apologizes for patient card data leak (2026.12.24): https://www.mt.co.kr/thebio/2026/12/24/2026122421173813975

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
