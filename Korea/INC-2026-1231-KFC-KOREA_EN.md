# [Incident Record] KFC Korea (KFC코리아) (internal groupware)

> Summary: Current and former staff: pay, account numbers, partial resident numbers; partner contacts; scale undisclosed. Groupware entered with account credentials; documents downloaded.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-KFC-KOREA |
| Target | KFC Korea (KFC코리아) (internal groupware) |
| Category | Domestic |
| Occurred | 12.26–12.28 |
| Disclosed | 12.31 |
| Type | Account misuse |
| Damage | Current and former staff: pay, account numbers, partial resident numbers; partner contacts; scale undisclosed |
| Cause | Groupware entered with account credentials; documents downloaded |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.26–12.28: An outsider used account credentials to enter the groupware and download documents. [Reported]
- Personnel orders, severance pay and tax deductions are included. [Reported]
- Some documents are still unchecked, so the damage may grow. [Reported]
- No link to the KFC Japan case (INC-2026-1223-KFC-JAPAN) is confirmed. [Reported]

## 2. Attack Techniques

- The attacker logged in with account credentials. How they were obtained is undisclosed. [Reported] ([DailySecu, KFC Korea hacked (2026.12.31)](https://www.dailysecu.com/news/articleView.html?idxno=210636))
- The company blocked the account and restricted outside access to the admin page. [Reported] ([Boannews, KFC Korea groupware hacked (2026.12.31)](https://www.boannews.com/news/articleView.html?idxno=148383))
- Where we looked: DailySecu, Boannews.

## 3. Prevention Checkpoints

- **Groupware:** Require MFA for outside access and open the admin page only inside the network.
- **HR documents:** Keep pay and account files out of approval attachments and in restricted storage.

## References

- DailySecu, KFC Korea hacked (2026.12.31): https://www.dailysecu.com/news/articleView.html?idxno=210636
- Boannews, KFC Korea groupware hacked (2026.12.31): https://www.boannews.com/news/articleView.html?idxno=148383

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
