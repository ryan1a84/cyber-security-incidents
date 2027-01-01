# [Incident Record] Woongjin (웅진) (SAP B1 Help support service)

> Summary: Users' name, mobile and email may have leaked; scale undisclosed. Support server infected with malware; path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-WOONGJIN-SAPB1 |
| Target | Woongjin (웅진) (SAP B1 Help support service) |
| Category | Domestic |
| Occurred | 12.17 |
| Disclosed | 12.24 |
| Type | Malware infection |
| Damage | Users' name, mobile and email may have leaked; scale undisclosed |
| Cause | Support server infected with malware; path under investigation |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.17 about 11:00: Malware was found while checking a server overload. [Official]
- 12.24: The notice became visible. At the time it was dated 12.28. [Reported]
- No actual leak is confirmed. It is separate from the employee data leak (INC-2026-1223-WOONGJIN-HOLDINGS). [Official]
- 12.28: The notice’s posting date was changed from 12.28 to 12.24. The text was unchanged and no correction was noted. [Reported]

## 2. Attack Techniques

- When the malware was installed, the route and any exfiltration are under investigation. [Official] ([Woongjin notice no. 631 on SAP B1 Help malware (dated 2026.12.28)](https://www.woongjin.com/customer/media/notice/ko/631))
- The company isolated the server, removed the malware and blocked the IPs used. [Official] ([Woongjin notice no. 631 on SAP B1 Help malware (dated 2026.12.28)](https://www.woongjin.com/customer/media/notice/ko/631))
- Where we looked: Woongjin notice no. 631, NBN TV.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check public support sites for unpatched flaws and web shells.
- **ERP customers:** Change ERP accounts that reused the support site password.

## References

- Woongjin notice no. 631 on SAP B1 Help malware (dated 2026.12.28): https://www.woongjin.com/customer/media/notice/ko/631
- NBN TV, Woongjin says names, phones and emails may have leaked (2026.12.24): https://www.nbntv.co.kr/news/articleView.html?idxno=4029728
- NBN TV, Woongjin changes notice date (2026.12.28): https://www.nbntv.co.kr/news/articleView.html?idxno=4029825

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
