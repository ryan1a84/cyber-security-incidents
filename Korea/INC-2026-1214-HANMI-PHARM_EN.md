# [Incident Record] Hanmi Pharmaceutical Group (한미약품그룹) (Hanmi Pharmaceutical, Hanmi Science, Online Pharm)

> Summary: Scale undisclosed; includes resident registration numbers, health information and accounts. Unauthorized access via abnormal calls; documents exfiltrated.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-HANMI-PHARM |
| Target | Hanmi Pharmaceutical Group (Hanmi Pharmaceutical, Hanmi Science, Online Pharm) |
| Category | Domestic |
| Occurred | 12.10 |
| Disclosed | 12.14 |
| Type | Abnormal system calls |
| Damage | Scale undisclosed; includes resident registration numbers, health information and accounts |
| Cause | Unauthorized access via abnormal calls; documents exfiltrated |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- Unauthorized access via abnormal system calls; personal data documents exfiltrated
- Intrusion around 03:00 on 12.10, confirmed 12.11, apology 12.14 [Official]
- Data of customers, shareholders, employees and job applicants, including resident registration numbers, health information, accounts and passport numbers [Reported]
- Attack IPs and unauthorized logins blocked, authorities notified, warning issued about impersonation phishing [Official]
- 12.22: Online Pharm notified more affected customers. Files for holiday gifts and plants held names, addresses, mobiles, emails, companies and titles. The scale is under investigation [Reported]

## 2. Attack Techniques

- An outsider entered the internal network via abnormal system calls and took personal data documents [Reported] ([EBN, Hanmi Pharmaceutical Group hit by cyberattack… personal data of customers, shareholders and employees leaked (2026.12.14)](https://www.ebn.co.kr/news/articleView.html?idxno=1734542))
- The group said it was difficult to identify per-person leaked items given the scale and format of the leaked data [Official] ([Supple (서플), Hanmi Pharmaceutical hack… customers' license numbers and even health/medical information possibly leaked (2026.12.14)](https://supple.kr/news/cmxn8daqzmax2vrxhgo9z3tp1))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: re-checked Edaily and Financial News originals (target system of the calls, login method and exfiltration path not stated); search 'Hanmi Pharmaceutical hack cause abnormal calls'; search 'Hanmi Science hack unauthorized login document exfiltration'; English search 'Hanmi Pharmaceutical hack'; related Medical Times and Digital Times articles (unrelated to the incident); EBN 12.14 original
- Boannews reported that NemesIIS attacks (CVE-2026-142748, unauthenticated remote code execution on IIS/ASP.NET) spread to Korea, with traces of web shell and loader deployment seen at Hanmi Pharmaceutical and Hanmi Science. A link to this leak is not proven. [Reported] ([Boannews, NemesIIS attacks spread in Korea (2026.12.22)](https://www.boannews.com/news/articleView.html?idxno=148151))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review externally callable system functions and login authentication. (based on inferred path)
- **Personal data documents:** Separate documents containing resident registration numbers and passport numbers into a dedicated repository.

## References

- Edaily (이데일리), Hanmi Pharmaceutical Group hack leaks personal data of customers, shareholders and employees (2026.12.14): https://edaily.co.kr/News/Read?mediaCodeNo=257&newsId=04214806645678520
- Financial News (파이낸셜뉴스), Hanmi Pharmaceutical Group hack leaks customer personal data (2026.12.14): https://www.fnnews.com/news/202612142006294614
- EBN, Hanmi Pharmaceutical Group hit by cyberattack… personal data of customers, shareholders and employees leaked (2026.12.14): https://www.ebn.co.kr/news/articleView.html?idxno=1734542
- Supple, Hanmi Pharmaceutical hack… customers' license numbers and even health/medical information possibly leaked (2026.12.14): https://supple.kr/news/cmxn8daqzmax2vrxhgo9z3tp1
- Boannews, NemesIIS attacks spread in Korea (2026.12.22): https://www.boannews.com/news/articleView.html?idxno=148151
- Hit News, Online Pharm confirms further customer data leak (2026.12.22): https://www.hitnews.co.kr/news/articleView.html?idxno=81929

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
