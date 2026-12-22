# [Incident Record] Sangsangin Plus Savings Bank (상상인플러스저축은행) (mobile e-approval system)

> Summary: Resident registration numbers and contacts; account numbers and passbook passwords added 12.16. External intrusion into the mobile e-approval system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1130-SANGSANGIN-PLUS-SB |
| Target | Sangsangin Plus Savings Bank (mobile e-approval system) |
| Category | Domestic |
| Occurred | 11.28 |
| Disclosed | 11.30 |
| Type | Internal system hack (path undisclosed) |
| Damage | Resident registration numbers and contacts; account numbers and passbook passwords added 12.16 |
| Cause | External intrusion into the mobile e-approval system; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-19 |

## 1. Incident Overview

- 11.28: The internal mobile e-approval system was hacked. eNewsToday gave the attack date as 11.30. [Reported]
- 11.30: The first incident became known. The leaked items were name, resident registration number, mobile number and date of birth, mostly in approval documents for long-overdue loan customers. The bank said account passwords, certificates and OTP were not included. [Reported]
- 12.16: A follow-up investigation additionally confirmed the leak of name, user ID, account number and 4-digit passbook password, and customers were notified by text message. [Reported]
- 12.18: It became public through media reports. No financial loss was confirmed, and the number of affected customers was not disclosed. [Reported]

## 2. Attack Techniques

- An external hacker reportedly breached the internal e-approval system; the intrusion path was not disclosed. [Reported] ([eNewsToday (이뉴스투데이), Sangsangin Plus Savings Bank customer data leaked in hack (2026.12.18)](http://www.enewstoday.co.kr/news/articleView.html?idxno=2506316))
- The bank said it blocked the intrusion path, replaced server access credentials and strengthened its fraud detection system (FDS). [Reported] ([Dailysecu, Sangsangin Plus Savings Bank hacking damage expands… even customers' passbook passwords leaked (2026.12.18)](https://www.dailysecu.com/news/articleView.html?idxno=210349))
- The internal management system and the banking system were separate, but approval documents appear to have contained account numbers and passbook passwords. [Inferred]
- Where we looked: Dailysecu, Boannews, Etoday and eNewsToday reports. The original November notice was not found.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start with authentication and patching on externally used mobile e-approval and groupware access paths.
- **Approval document cleanup:** Prevent credentials such as passbook passwords from remaining in approval bodies and attachments, and delete past documents.
- **Investigation scope:** Confirm all data taken in the same intrusion before the first announcement. This time the items grew 18 days later.

## References

- Dailysecu (데일리시큐), Sangsangin Plus Savings Bank hacking damage expands… even customers' passbook passwords leaked (2026.12.18): https://www.dailysecu.com/news/articleView.html?idxno=210349
- Boannews (보안뉴스), Sangsangin Plus Savings Bank personal credit information leak (2026.12.18): https://www.boannews.com/news/articleView.html?idxno=148100
- Etoday (이투데이), Sangsangin Plus Savings Bank leaks data again after 18 days… even passbook passwords (2026.12.18): https://www.etoday.co.kr/news/view/2662749
- eNewsToday (이뉴스투데이), Sangsangin Plus Savings Bank customer data leaked in hack (2026.12.18): http://www.enewstoday.co.kr/news/articleView.html?idxno=2506316

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
