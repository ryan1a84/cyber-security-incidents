# [Incident Record] eMoney (이머니) (Stock Information Service X1 (엑스원))

> Summary: 8 items including paying customers' names, contact details and payment history; scale undisclosed. Expert account takeover and server file access; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-EMONEY-XONE |
| Target | eMoney (Stock Information Service X1) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.24 |
| Type | Account takeover |
| Damage | 8 items including paying customers' names, contact details and payment history; scale undisclosed |
| Cause | Expert account takeover and server file access; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.20: The company confirmed that some customers' information had leaked after "payment refund" contacts impersonating the company, and on the same day found signs of expert account takeover and server file access. [Reported]
- 11.24: It posted a "Notice of possible personal information leak" on the X1 website and informed all paying customers of the affected system. The 8 items are name, mobile phone number, user ID, one-way encrypted password, age group, used/paid service name, payment date and time, and payment amount. [Reported]
- 11.26: Dailysecu (데일리시큐) reported that the company had reported to KISA and commissioned an external specialist investigation. The initial breach date and total scale are under investigation. [Reported]

## 2. Attack Techniques

- The company said it confirmed signs that an expert account had been taken over and server files accessed, and explained that it blocked the hijacked account, fixed the vulnerability and closed the access path. [Reported] ([Dailysecu, [Exclusive] Signs of hacking at Daou Kiwoom Group affiliate eMoney's 'X1'… customer personal information leaked, even refund impersonation (2026.11.26)](https://www.dailysecu.com/news/articleView.html?idxno=209765))
- The leaked payment information was used in refund contacts impersonating the company, and the company first became aware of the leak through these contacts. [Reported] ([Dailysecu, [Exclusive] Signs of hacking at Daou Kiwoom Group affiliate eMoney's 'X1'… customer personal information leaked, even refund impersonation (2026.11.26)](https://www.dailysecu.com/news/articleView.html?idxno=209765))

## 3. Prevention Checkpoints

- **Expert (partner) accounts:** Apply multi-factor authentication and access IP restrictions to expert admin functions, and narrow permission to view customer payment information to each expert's own customers.
- **Detection:** Keep separate logs of server file access and bulk lookups by expert accounts, and alert on access that deviates from normal.
- **Reducing damage:** Tell paying customers specifically about the refund impersonation scam, and do not keep payment history files on servers in plaintext.

## References

- Dailysecu, [Exclusive] Signs of hacking at Daou Kiwoom Group affiliate eMoney's 'X1'… customer personal information leaked, even refund impersonation (2026.11.26): https://www.dailysecu.com/news/articleView.html?idxno=209765

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
