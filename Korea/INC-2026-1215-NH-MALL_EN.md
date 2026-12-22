# [Incident Record] Nonghyup Mall (농협몰, NH싱씽몰)

> Summary: 20 items incl. member, order, card (with CVC) and account data (mostly encrypted); scale undisclosed. Unauthorized external access; path and vulnerability undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-NH-MALL |
| Target | Nonghyup Mall (농협몰, NH싱씽몰) |
| Category | Domestic |
| Occurred | 12.10 |
| Disclosed | 12.15 |
| Type | Unauthorized external access to shopping mall |
| Damage | 20 items incl. member, order, card (with CVC) and account data (mostly encrypted); scale undisclosed |
| Cause | Unauthorized external access; path and vulnerability undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-20 |

## 1. Incident Overview

- 12.10 20:10: Unauthorized external access to the system occurred. [Reported]
- 12.15: The company posted a notice on its website about the leak and apologized. The number of victims was not disclosed. [Reported]
- 20 items: name, ID, member number, membership status, last login, last change time and changer ID, password and date of birth (encrypted), mobile (plain and encrypted), card number, expiry and CVC (encrypted), account holder and account number (encrypted), orderer name and address, agricultural food voucher member number and linkage data (CI, encrypted). The company said the decryption keys did not leak. [Reported]
- It blocked the attack IPs and intrusion path, restricted overseas access, reported to KISA and the PIPC, reset affected customers’ passwords, and opened a leak lookup service. [Reported]

## 2. Attack Techniques

- The intrusion path, exploited vulnerability and number of victims were not disclosed. [Reported] ([Dailysecu, Nonghyup Mall hack leaks customer personal data… including card numbers, CVC and account numbers (2026.12.19)](https://www.dailysecu.com/news/articleView.html?idxno=210360))
- Why CVC was stored together with card numbers and expiry dates, and for how long, was not explained. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210360))
- Since overseas access was restricted in response, the attack likely came from overseas IPs. [Inferred]
- Where we looked: Dailysecu report, web search (no further disclosure).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check access control on web and admin paths that reach the member DB, and the overseas access policy.
- **Payment data:** Do not store CVC after authorization (card industry PCI DSS standard), and replace card numbers with payment gateway tokens.
- **Key management:** Keep decryption keys in an HSM or KMS separate from the DB server, and log key access.

## References

- Dailysecu, Nonghyup Mall hack leaks customer personal data… including card numbers, CVC and account numbers (2026.12.19): https://www.dailysecu.com/news/articleView.html?idxno=210360

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
