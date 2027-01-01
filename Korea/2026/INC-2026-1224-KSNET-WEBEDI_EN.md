# [Incident Record] KSNET (케이에스넷) (WEBEDI service for merchants)

> Summary: 3,066 card numbers and expiry dates (duplicates removed). Exploited an authentication flaw in WEBEDI.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-KSNET-WEBEDI |
| Target | KSNET (케이에스넷) (WEBEDI service for merchants) |
| Category | Domestic |
| Occurred | 11.22~11.24 |
| Disclosed | 12.24 |
| Type | Unauthorized access through an authentication flaw |
| Damage | 3,066 card numbers and expiry dates (duplicates removed) |
| Cause | Exploited an authentication flaw in WEBEDI |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-26 |

## 1. Incident Overview

- 11.22 01:50 to 11.24 02:05: Estimated period of the leak. [Official]
- 12.22 17:52: The leak was noticed, about a month after it began. [Official]
- 12.24: A notice was posted. The FSS, PIPC and KISA were told. [Official]
- The notice does not give the number of merchants affected or say whether people were notified. [Reported]

## 2. Attack Techniques

- An outside attacker got in through an authentication flaw in WEBEDI. [Official] ([KSNET, Notice of personal data leak (2026.12.24)](https://www.ksnet.co.kr/support/notice/ca6ac506-49ac-4a81-9db5-8266ff23dc74))
- The company blocked the attacking IPs, tightened the allowed IP list and changed account passwords. [Official] ([KSNET, Notice of personal data leak (2026.12.24)](https://www.ksnet.co.kr/support/notice/ca6ac506-49ac-4a81-9db5-8266ff23dc74))
- The exact flaw type is undisclosed. [Official] ([KSNET, Notice of personal data leak (2026.12.24)](https://www.ksnet.co.kr/support/notice/ca6ac506-49ac-4a81-9db5-8266ff23dc74))
- Where we looked: KSNET notice, NBN TV.

## 3. Prevention Checkpoints

- **Merchant web services:** Have the server recheck login and merchant rights on every query.
- **Card numbers:** Put only masked values in merchant screens and responses.
- **Detection:** Raise an alert when one IP reads many merchants' records in a row.

## References

- KSNET, Notice of personal data leak (2026.12.24): https://www.ksnet.co.kr/support/notice/ca6ac506-49ac-4a81-9db5-8266ff23dc74
- NBN TV, KSNET leaks 3,066 card numbers and expiry dates (2026.12.25): https://www.nbntv.co.kr/news/articleView.html?idxno=4029734

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
