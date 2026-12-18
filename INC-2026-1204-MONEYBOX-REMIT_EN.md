# [Incident Record] Moneybox Remit (머니박스레밋) (small-amount overseas remittance)

> Summary: Unauthorized transfer of company operating funds; customer names and bank names. External hack; intrusion path and transfer method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-MONEYBOX-REMIT |
| Target | Moneybox Remit (small-amount overseas remittance) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.4 |
| Type | Hack and unauthorized transfer of operating funds |
| Damage | Unauthorized transfer of company operating funds; customer names and bank names |
| Cause | External hack; intrusion path and transfer method undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.2: Recognized a security incident from an external hacking attack in the morning, and confirmed a customer personal data leak on the 3rd. [Reported]
- 12.4: In a statement, said the money transferred without authorization was "company operating funds, not funds held by customers." At that time it said there were no signs of customer data leakage. [Official]
- 12.6: A homepage apology announced the leak of customer names and the names of banks used, and said it reported to the Financial Supervisory Service (FSS) and to KISA and PIPC. [Reported]
- 12.9: The transfer amount, whether it was recovered, and the number of affected customers were not disclosed. [Reported]

## 2. Attack Techniques

- It was confirmed as an external hack, but the path to internal systems and the funds transfer method were not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Overseas remittance firm Moneybox Remit hacked… company operating funds transferred without authorization and customer personal data leaked too (2026.12.9)](https://www.dailysecu.com/news/articleView.html?idxno=210086))
- Around the same time, small-amount overseas remittance firm E9pay (이나인페이) also suffered an unauthorized transfer of operating funds and a leak of 258 customers' data, but no link between the two incidents' attackers or methods has been confirmed. [Reported] ([Dailysecu, [Exclusive] Overseas remittance firm Moneybox Remit hacked… company operating funds transferred without authorization and customer personal data leaked too (2026.12.9)](https://www.dailysecu.com/news/articleView.html?idxno=210086))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu 12.9 article

## 3. Prevention Checkpoints

- **Cause undisclosed:** Replace all accounts and firm banking integration keys with authority to transfer operating funds, and add two-person approval over a separate channel to transfer approval.
- **Cause undisclosed:** Apply anomaly rules that automatically hold transfers with unusual recipient accounts, amounts, or times to operating fund accounts as well.

## References

- Dailysecu, [Exclusive] Overseas remittance firm Moneybox Remit hacked… company operating funds transferred without authorization and customer personal data leaked too (2026.12.9): https://www.dailysecu.com/news/articleView.html?idxno=210086

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
