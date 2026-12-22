# [Incident Record] Hyosung FMS (효성에프엠에스) (auto-debit and electronic payment system)

> Summary: Names and contact details, some masked bank account and card numbers, scale undisclosed. Abnormal access to the system after the integration program's access credentials were exposed externally.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-HYOSUNG-FMS |
| Target | Hyosung FMS (auto-debit and electronic payment system) |
| Category | Domestic |
| Occurred | 11.28 |
| Disclosed | 12.4 |
| Type | Abuse of exposed access credentials |
| Damage | Names and contact details, some masked bank account and card numbers, scale undisclosed |
| Cause | Abnormal access to the system after the integration program's access credentials were exposed externally |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-17 |

## 1. Incident Overview

- 11.28: At around 11:09 a.m., the integration program's access credentials were exposed externally, and abnormal access to the system using them occurred. [Reported]
- 12.4: In an apology on its website, the company announced the leak of names, phone numbers, some emails and addresses, and partially masked bank account and card numbers, and said it had blocked the access path, changed the access credentials and reported to the relevant authorities. [Official]
- 12.5: Within the confirmed scope there are no reports of misuse, and the number of affected people was not disclosed. [Reported]
- 12.7: Table-order company Menuit (메뉴잇), which had entrusted payment processing to the company, announced on its website the leak of customers' names, phone numbers and partially masked bank account and card numbers. It was reported that Menuit received notification on 12.4, but the member ID list it was given did not match its own systems, making it hard to identify affected customers. [Reported]

## 2. Attack Techniques

- The integration program's access credentials were exposed externally, and abnormal access to the system using this information occurred. How they were exposed was not disclosed. [Reported] ([Digital Today (디지털투데이) (English), Hyosung FMS data leak exposes customer names, contact details and partially masked card numbers (2026.12.5)](https://www.digitaltoday.co.kr/en/view/135381/hyosung-fms-data-leak-exposes-customer-names-contact-details-and-partially-masked-card-numbers))

## 3. Prevention Checkpoints

- **Integration access credentials:** Remove fixed access credentials embedded in integration programs and replace them with per-customer short-lived tokens and IP restrictions, so they can be revoked immediately on exposure.
- **Detection:** Catch unusual IPs, times and query volumes on integration accounts in real time.
- **Reducing damage:** Widen the masking of bank account and card numbers returned through the integration path, and warn customers about contacts impersonating financial institutions.

## References

- Digital Today (English), Hyosung FMS data leak exposes customer names, contact details and partially masked card numbers (2026.12.5): https://www.digitaltoday.co.kr/en/view/135381/hyosung-fms-data-leak-exposes-customer-names-contact-details-and-partially-masked-card-numbers
- Dailysecu (데일리시큐), Hyosung FMS hacking aftermath spreads… table-order company Menuit customer data leaked (2026.12.16): https://www.dailysecu.com/news/articleView.html?idxno=210284

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
