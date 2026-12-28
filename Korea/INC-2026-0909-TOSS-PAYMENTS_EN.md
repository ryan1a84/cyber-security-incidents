# [Incident Record] Toss Payments (토스페이먼츠)

> Summary: 4,131 payment records (2,671 people), masked card numbers. A merchant site exposed its payment integration key; a third party queried payment history.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0909-TOSS-PAYMENTS |
| Target | Toss Payments |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 9.9 |
| Type | Abuse of exposed key |
| Damage | 4,131 payment records (2,671 people), masked card numbers |
| Cause | A merchant site exposed its payment integration key; a third party queried payment history |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- A merchant site exposed its payment integration key; a third party queried payment history
- Payment history was queried after additional information was collected using the integration key of one specific merchant [Official]
- Access path blocked, all affected people notified, reported to the Financial Supervisory Service (FSS) and the Financial Services Commission [Official]
- The FSS moved from an on-site check to a formal inspection and is reviewing the possibility that the attacker IPs are Chinese [Reported]
- The 12.24 abuse of a PaynowBiz test merchant API key is recorded separately (INC-2026-1227-TOSS-PAYMENTS-PAYNOWBIZ). [Inferred]

## 2. Attack Techniques

- The company said there was no attempt to intrude into its own systems and that it was not hacking or a vulnerability attack. [Official] ([Bizwatch (비즈워치), Toss Payments and Coam Payments payment history leaked (2026.9.9)](https://news.bizwatch.co.kr/article/finance/2026/09/09/0025))
- The FSS received a tip by email and launched an on-site inspection together with Coam Payments (코엠페이먼츠). [Reported] ([Bizwatch, Toss Payments and Coam Payments payment history leaked (2026.9.9)](https://news.bizwatch.co.kr/article/finance/2026/09/09/0025))
- Coam Payments, reported in the same tip, was reportedly hit by a hacking attack from August 30 to September 1. [Reported] ([Bizwatch, Toss Payments and Coam Payments payment history leaked (2026.9.9)](https://news.bizwatch.co.kr/article/finance/2026/09/09/0025))
- The full access logs were analyzed to identify the queried records and scope. [Official] ([Byline Network (바이라인네트워크), 4,131 Toss Payments merchant payment records queried (2026.9.9)](https://byline.network/2026/09/0909-6/))
- Reportedly, the claim that the attacker is Chinese has not been confirmed. [Reported] ([Bizwatch, Toss Payments and Coam Payments payment history leaked (2026.9.9)](https://news.bizwatch.co.kr/article/finance/2026/09/09/0025))

## 3. Prevention Checkpoints

- **Merchant sites:** Check whether payment integration keys are exposed in pages and scripts.
- **Payment history queries:** Bind calling IPs to the merchant so that queries cannot be made with the integration key alone.
- **Integration key usage:** Detect unusual query volumes on a single merchant key.

## References

- Byline Network, Toss Payments: 4,131 merchant payment records queried (2026.9.9): https://byline.network/2026/09/0909-6/
- MTN, Toss Payments merchant integration key exposed… payment network security 'homework' (2026.9.9): https://news.mtn.co.kr/news-detail/2026090914330522394
- Bizwatch, Toss Payments and Coam Payments payment history leaked (2026.9.9): https://news.bizwatch.co.kr/article/finance/2026/09/09/0025

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
