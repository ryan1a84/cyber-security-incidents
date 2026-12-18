# [Incident Record] Spoon (스푼) (Giftyl (기프티엘) mobile gift vouchers)

> Summary: Names, contact details and refund accounts of 18,359 customers. Unauthorized external access; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1025-GIFTYL |
| Target | Spoon (Giftyl mobile gift vouchers) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.25 |
| Type | Unauthorized access (path undisclosed) |
| Damage | Names, contact details and refund accounts of 18,359 customers |
| Cause | Unauthorized external access; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.22: The operator Spoon confirmed that some customers' personal data had been leaked through unauthorized external access. [Official]
- 10.25: It announced the incident on its website and said it had blocked the attacking IPs, notified affected customers individually, and reported to the relevant agencies and requested an investigation. [Official]
- 10.26: Reports said the leak covered 18,359 people and included names, mobile phone numbers, emails and refund bank account numbers. No financial damage has been confirmed. [Reported]

## 2. Attack Techniques

- The company said only that it was unauthorized external access (hacking) and did not disclose the intrusion path or vulnerability. [Reported] ([SBS Biz, Lotte affiliate Giftyl leaks customer data… refund account numbers also stolen (2026.10.25)](https://biz.sbs.co.kr/amp/article/20000341966))
- The company said it had blocked the attacking IPs. [Reported] ([SBS Biz, Lotte affiliate Giftyl leaks customer data… refund account numbers also stolen (2026.10.25)](https://biz.sbs.co.kr/amp/article/20000341966))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: SBS Biz; Saturday Economy (토요경제); web search (Giftyl Spoon leak)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking authentication and query permissions on the voucher lookup and refund processing screens and APIs, and admin account access logs.
- **Cause undisclosed:** Separately warn customers whose refund accounts were leaked to watch for account-related impersonation contacts.

## References

- SBS Biz, Lotte affiliate Giftyl leaks customer data… refund account numbers also stolen (2026.10.25): https://biz.sbs.co.kr/amp/article/20000341966
- Saturday Economy, Hacking incident at Lotte affiliate Giftyl… personal data of 18,359 people leaked (2026.10.26): https://sateconomy.co.kr/news/view/1065572024193417

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
