# [Incident Record] Welcome Payments (웰컴페이먼츠) (PG merchant admin page)

> Summary: Payment data and billing keys of 1,327 people; partial masked card numbers of 35. Abnormal access to the merchant admin page; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1120-WELCOME-PAYMENTS |
| Target | Welcome Payments (PG merchant admin page) |
| Category | Domestic |
| Occurred | 11.4 |
| Disclosed | 11.20 |
| Type | Abnormal access to admin page |
| Damage | Payment data and billing keys of 1,327 people; partial masked card numbers of 35 |
| Cause | Abnormal access to the merchant admin page; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.4: There was abnormal access to the merchant admin page for about 45 hours, from 11:00 on 11.4 to 8:00 on 11.6. [Reported]
- 11.17: At 19:52 the company confirmed the personal data leak and reported to the Financial Supervisory Service (FSS), the Financial Services Commission and the PIPC. [Reported]
- 11.20: It issued a leak notification and apology (1,388 people), revised to 1,326 on 11.24 and 1,327 on 11.26. Items include name, mobile number, email, merchant name, order number, TID, billing key and payment amount; it said card passwords and CVCs were not stored and so were not included. [Reported]
- 12.3: In its 4th notice, it additionally confirmed a leak of partial masked card numbers of 35 people and informed them by text message. [Reported]

### Downstream/chain impact and follow-up notices

- 12.3: In its 4th notice, Welcome Payments said partial masked card numbers of 35 of the 1,327 people had also leaked, and informed those customers by text message. [Reported]

## 2. Attack Techniques

- There was abnormal access to the merchant admin page for about 45 hours from 11.4 to 11.6, and the leak was confirmed 11 days after access ended (11.17). [Reported] ([Dailysecu (데일리시큐), Welcome Payments hack: leak size revised again… payment data of 1,327 leaked (2026.11.26)](https://www.dailysecu.com/news/articleView.html?idxno=209773))
- The initial intrusion path, exploited vulnerability and attack method were not disclosed. The company said it blocked the access path, revoked related accounts and access rights, and checked all vulnerabilities. [Reported] ([Dailysecu, Welcome Payments hack: leak size revised again… payment data of 1,327 leaked (2026.11.26)](https://www.dailysecu.com/news/articleView.html?idxno=209773))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu articles of 11.26 and 12.4 (the company notice URL is not in the articles)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Put multi-factor authentication and source IP restrictions on the merchant admin page, and catch bulk payment data lookups with real-time alerts, to close the 11-day gap before confirmation.
- **Cause undisclosed:** Revoke and reissue leaked billing keys to prevent abuse of automatic payments.

## References

- Dailysecu, Welcome Payments hack: leak size revised again… payment data of 1,327 leaked (2026.11.26): https://www.dailysecu.com/news/articleView.html?idxno=209773
- Dailysecu, Welcome Payments hack: partial card numbers also leaked… 35 more customers notified (2026.12.4): https://www.dailysecu.com/news/articleView.html?idxno=209952

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
