# [Incident Record] Publog (퍼블로그) (photo printing and photobook service)

> Summary: Members' IDs, passwords, names, contact details; scale undisclosed. External attacker accessed the member DB; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1201-PUBLOG |
| Target | Publog (photo printing and photobook service) |
| Category | Domestic |
| Occurred | 11.9 |
| Disclosed | 12.1 |
| Type | Unauthorized member DB access |
| Damage | Members' IDs, passwords, names, contact details; scale undisclosed |
| Cause | External attacker accessed the member DB; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.9: For about 5 hours, from around 11 p.m. to around 4 a.m. on the 10th, an external attacker accessed the member database without authorization. [Reported]
- 11.26: Signs of the leak were confirmed during a database review — 17 days after the intrusion. [Reported]
- 12.1: The leak of regular members' IDs, passwords, names, emails and mobile phone numbers, data of SNS-registered members and non-member orderers, and app device unique IDs, and the report to the PIPC and KISA, were reported. The company said payment information and SNS account passwords were not leaked. [Reported]
- 12.1: The company said it has encrypted all member passwords and requires a reset after identity verification at login. Whether they were encrypted at the time of the leak and the number of affected people were not disclosed. [Reported]

## 2. Attack Techniques

- The company said only that it was a hacking attack by an external attacker and did not disclose the path used to access the DB. [Reported] ([Dailysecu, Publog hacked… customer IDs, passwords, mobile phone numbers and other personal data leaked (2026.12.1)](https://www.dailysecu.com/news/articleView.html?idxno=209864))
- It took 17 days from the intrusion (11.9–10) to confirmation (11.26), and it was discovered during a DB review. [Reported] ([Dailysecu, Publog hacked… customer IDs, passwords, mobile phone numbers and other personal data leaked (2026.12.1)](https://www.dailysecu.com/news/articleView.html?idxno=209864))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu 12.1 article

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review web/admin paths and DB accounts that reach the member DB, and store passwords only as salted one-way hashes.
- **Cause undisclosed:** Alert on unusual DB queries such as bulk queries in the early morning, to cut the 17 days it took to confirm.
- **Cause undisclosed:** Advise members whose passwords were leaked to also change them on other services where they use the same password.

## References

- Dailysecu, Publog hacked… customer IDs, passwords, mobile phone numbers and other personal data leaked (2026.12.1): https://www.dailysecu.com/news/articleView.html?idxno=209864

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
