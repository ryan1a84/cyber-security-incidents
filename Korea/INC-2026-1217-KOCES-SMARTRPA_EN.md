# [Incident Record] Korea Credit Card Electronic Settlement (한국신용카드결제, KOCES) (merchant settlement SmartRPA)

> Summary: Customer number, name, card number, cash receipt mobile and hospital patient numbers; scale undisclosed. Unauthorized access with a stolen SmartRPA admin account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-KOCES-SMARTRPA |
| Target | Korea Credit Card Electronic Settlement (한국신용카드결제, KOCES) (merchant settlement SmartRPA) |
| Category | Domestic |
| Occurred | 12.12 |
| Disclosed | 12.17 |
| Type | Admin account takeover |
| Damage | Customer number, name, card number, cash receipt mobile and hospital patient numbers; scale undisclosed |
| Cause | Unauthorized access with a stolen SmartRPA admin account |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.12: Unauthorized access to SmartRPA about 11:24 a.m. Noticed about 6:51 p.m. on 12.16. [Reported]
- 12.17: Reported to the FSS, PIPC and KISA. The notice and press reports came on 12.23. [Reported]
- Card numbers were encrypted, but a decryption function was found to have run. Whether plaintext leaked is being checked. Expiry dates and CVC were not included. [Reported]
- Knock-on damage: Seoul Paik Hospital (patient number, name), Ilsan Paik Hospital (patient number) and International St. Mary's Hospital (patient numbers of some 2020.7–2025.12 payers). [Official/Reported]
- 12.24: Sanggye, Busan, Ilsan and Haeundae Paik Hospitals announced leaks of customer and card numbers. Some card payers from 2021.1 to 2026.10 are affected; the number is undisclosed. The hospitals were told only on 12.21. [Reported]
- SmartRPA at Korea Payment Networks was also accessed on the same day (12.12). See the separate record INC-2026-1224-KPN-SMARTRPA. [Reported]
- 12.30: Card numbers of some K bank customers also leaked in this incident. The bank advises suspension and free reissue. Shinhan Card advised reissue too. Counts are undisclosed. [Reported]

## 2. Attack Techniques

- The attacker took over a SmartRPA admin account. How is undisclosed. [Reported] ([Dailysecu, KOCES hacked; card numbers and hospital patient data leaked (2026.12.23)](https://www.dailysecu.com/news/articleView.html?idxno=210469))
- The system is supplied and run under contract by Hanwoori IT. It is separate from the card approval network (VAN). [Reported] ([Dailysecu, KOCES hacked; card numbers and hospital patient data leaked (2026.12.23)](https://www.dailysecu.com/news/articleView.html?idxno=210469))
- Encrypted card numbers and decryption functions were run together. [Reported] ([Boannews, KOCES settlement system breached (2026.12.23)](https://www.boannews.com/news/articleView.html?idxno=148203))
- Where we looked: Dailysecu, Boannews, International St. Mary's Hospital notice, Financial News.

## 3. Prevention Checkpoints

- **Admin accounts:** Put MFA and IP limits in place beforehand. Here they came after the incident.
- **Decryption:** Separate keys so that business accounts cannot call decryption functions.
- **Hospitals and merchants:** Send settlement vendors only numbers, not patient names.

## References

- Dailysecu, KOCES hacked; card numbers and hospital patient data leaked (2026.12.23): https://www.dailysecu.com/news/articleView.html?idxno=210469
- Boannews, KOCES settlement system breached (2026.12.23): https://www.boannews.com/news/articleView.html?idxno=148203
- International St. Mary's Hospital notice (2026.12.23): https://www.ish.or.kr/main/contents.do?proc_type=view&a_num=95162410&b_num=12720
- NBN TV, Card numbers leaked at Sanggye, Busan, Ilsan and Haeundae Paik Hospitals (2026.12.26): https://www.nbntv.co.kr/news/articleView.html?idxno=4029745
- Financial News, KOCES leak exposes patient names and numbers (2026.12.23): https://www.fnnews.com/news/202612231431216233
- Financial News, K bank card numbers leaked via VAN company hack (2026.12.30): https://www.fnnews.com/news/202612301621026399

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
