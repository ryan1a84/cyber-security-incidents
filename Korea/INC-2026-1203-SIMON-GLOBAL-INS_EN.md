# [Incident Record] Simon Global Insurance Brokerage (사이먼글로벌보험중개) (group accident insurance app)

> Summary: Up to about 20 items incl. resident registration numbers and diagnoses; scale undisclosed. Exploitation of an authentication vulnerability in the group accident insurance app; Excel download path suspected.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1203-SIMON-GLOBAL-INS |
| Target | Simon Global Insurance Brokerage (사이먼글로벌보험중개) (group accident insurance app) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.3 |
| Type | App authentication vulnerability |
| Damage | Up to about 20 items incl. resident registration numbers and diagnoses; scale undisclosed |
| Cause | Exploitation of an authentication vulnerability in the group accident insurance app; Excel download path suspected |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Late November: the company belatedly confirmed signs that personal data was leaked in an attack that took place in 2025 (time of occurrence under investigation). [Reported]
- 12.3: It published an apology in the CEO's name and announced blocking of the Excel download path, shutdown of the app server, rotation of access keys, restriction of access IPs and reporting to the relevant authorities. [Official]
- 12.5: Leaked items include Korean and English names, resident registration numbers, contacts, insurance enrollment and accident information, and disease diagnoses, but the number of affected people and the number of related insurers and client companies were not disclosed. [Reported]

## 2. Attack Techniques

- An unidentified attacker exploited an authentication vulnerability in the group accident insurance app run by the company to access personal data illegally. [Official] ([Dailysecu (데일리시큐), [Exclusive] Simon Global Insurance Brokerage hacked…risk of leak of resident registration numbers and disease diagnoses; last year's hack confirmed this year (2026.12.5)](https://www.dailysecu.com/news/articleView.html?idxno=209980))
- Because the company blocked the Excel file download path after detecting the incident, the possibility of exfiltration through this function has been raised, but the number of downloads and the scale of exfiltration were not confirmed. [Reported] ([Dailysecu, [Exclusive] Simon Global Insurance Brokerage hacked…risk of leak of resident registration numbers and disease diagnoses; last year's hack confirmed this year (2026.12.5)](https://www.dailysecu.com/news/articleView.html?idxno=209980))
- The attack happened in 2025 and the company only confirmed signs of it in late November 2026, unaware of the breach for nearly a year. [Reported] ([Dailysecu, [Exclusive] Simon Global Insurance Brokerage hacked…risk of leak of resident registration numbers and disease diagnoses; last year's hack confirmed this year (2026.12.5)](https://www.dailysecu.com/news/articleView.html?idxno=209980))

## 3. Prevention Checkpoints

- **Group insurance app and admin API:** Apply server-side authentication and authorization checks to every lookup and Excel download request, and require separate approval and record-count limits for bulk downloads.
- **Detection:** Keep access logs for Excel downloads and bulk lookups, and alert on bulk extraction from unusual accounts or IPs.
- **Damage reduction:** Mask or remove sensitive items such as resident registration numbers and diagnoses from app lookup screens and download files, and shorten retention periods.

## References

- Dailysecu, [Exclusive] Simon Global Insurance Brokerage hacked…risk of leak of resident registration numbers and disease diagnoses; last year's hack confirmed this year (2026.12.5): https://www.dailysecu.com/news/articleView.html?idxno=209980

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
