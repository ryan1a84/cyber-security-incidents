# [Incident Record] Korea Payment Networks (한국결제네트웍스) (merchant system SmartRPA, SNUH)

> Summary: 354,537 transaction records, incl. 2014 card numbers and expiry dates and SNUH patient numbers. Outside access to the merchant system SmartRPA; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-KPN-SMARTRPA |
| Target | Korea Payment Networks (한국결제네트웍스) (merchant system SmartRPA, SNUH) |
| Category | Domestic |
| Occurred | 12.12 |
| Disclosed | 12.24 |
| Type | Unauthorized access |
| Damage | 354,537 transaction records, incl. 2014 card numbers and expiry dates and SNUH patient numbers |
| Cause | Outside access to the merchant system SmartRPA; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.12 about 06:58: An outsider accessed SmartRPA. [Reported]
- 12.23 about 14:20: Seoul National University Hospital was told, 11 days later. [Reported]
- Knock-on damage: Seoul National University Hospital, some payers from January–March and August. It posted a notice on 12.24. CVC and medical data were not included. [Reported]
- The date and product name match the KOCES SmartRPA breach (INC-2026-1217-KOCES-SMARTRPA). Whether it was the same attack is not confirmed. [Inferred]
- In all, 354,537 transaction records leaked: 275,751 from January to March and August this year, and 78,786 from 2014. The company says this year’s data was masked and hashed. [Reported]
- Access lasted about 34 hours, until 17:27 on 12.13, and was detected on 12.19. The company notice is dated 12.21; this record uses the hospital notice date (12.24). [Reported]

## 2. Attack Techniques

- SmartRPA was accessed without authorization. The method is undisclosed. [Reported] ([Dailysecu, SNUH patient data leaked; Busan metro app also breached (2026.12.25)](https://www.dailysecu.com/news/articleView.html?idxno=210490))
- The company stopped the web service and blocked outside access. [Reported] ([Money Today, SNUH apologizes for patient card data leak (2026.12.24)](https://www.mt.co.kr/thebio/2026/12/24/2026122421173813975))
- Where we looked: Dailysecu, Money Today. The company notice was not read directly.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check SmartRPA admin accounts and outside access routes.
- **Old records:** Card numbers from 2014 remained. Delete data past its retention period.
- **Hospitals and merchants:** Check whether your payment vendor uses the same product.

## References

- Dailysecu, SNUH patient data leaked; Busan metro app also breached (2026.12.25): https://www.dailysecu.com/news/articleView.html?idxno=210490
- Money Today, SNUH apologizes for patient card data leak (2026.12.24): https://www.mt.co.kr/thebio/2026/12/24/2026122421173813975
- Dailysecu, 354,537 KPN transaction records leaked (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210544

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
