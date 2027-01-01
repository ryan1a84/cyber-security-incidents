# [Incident Record] SmartCara (스마트카라) (food waste disposer service request system)

> Summary: Name, phone, address and inquiry of service customers from 2022.1 to 2026.9; scale undisclosed. Service system credentials exposed, leading to unauthorized access.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-SMARTCARA-AS |
| Target | SmartCara (스마트카라) (food waste disposer service request system) |
| Category | Domestic |
| Occurred | 12.18 |
| Disclosed | 12.21 |
| Type | Exposed credentials |
| Damage | Name, phone, address and inquiry of service customers from 2022.1 to 2026.9; scale undisclosed |
| Cause | Service system credentials exposed, leading to unauthorized access |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.18: Unauthorized access and the leak were confirmed. [Reported]
- 12.21: An apology was posted. Resident numbers and payment data were never collected. The old system will not be restarted. [Reported]

## 2. Attack Techniques

- Credentials for the service request system were exposed, leading to unauthorized access. How they were exposed is undisclosed. [Reported] ([Dailysecu, SmartCara customer data leaked in service system hack (2026.12.23)](https://www.dailysecu.com/news/articleView.html?idxno=210454))
- Where we looked: Dailysecu, KPI News.

## 3. Prevention Checkpoints

- **Credentials:** Search code, documents and shared folders for credentials and replace any found.
- **Retention:** Delete closed service records on a schedule. Four years and eight months of records remained.

## References

- Dailysecu, SmartCara customer data leaked in service system hack (2026.12.23): https://www.dailysecu.com/news/articleView.html?idxno=210454
- KPI News, SmartCara also leaks personal data after Coway (2026.12.22): https://www.kpinews.kr/newsView/1065596528887228

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
