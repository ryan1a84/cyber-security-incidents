# [Incident Record] JETRO (overseas company survey, contractor server, Japan)

> Summary: 29,122 people’s names, contacts and survey site passwords; answers from 6,358 companies. Unauthorized access to a contractor server; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-JETRO-SURVEY-VENDOR |
| Target | JETRO (overseas company survey, contractor server, Japan) |
| Category | Overseas |
| Occurred | 12.20 |
| Disclosed | 12.28 |
| Type | Supply chain |
| Damage | 29,122 people’s names, contacts and survey site passwords; answers from 6,358 companies |
| Cause | Unauthorized access to a contractor server; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.20 to 12.21: A contractor server was accessed. The contractor shut it down on 12.21. [Official]
- Sales scale, addresses, industry, headcount and both choice and free-text answers also leaked. [Official]
- 87 Japanese companies in Korea also answered. Whether their data leaked is not confirmed. [Reported]
- No link to the customer page case (INC-2026-1210-JETRO-CUSTOMER-PAGE) has been stated. [Reported]

## 2. Attack Techniques

- The method and the contractor’s name are undisclosed. [Official] ([JETRO, Personal data leak from contractor server (2026.12.28)](https://www.jetro.go.jp/news/announcement/2026/91f00e0185a5b19a.html))
- Where we looked: JETRO announcement, Daily Secu.

## 3. Prevention Checkpoints

- **Survey contractors:** Store survey passwords as hashes and separate contacts from answers once the survey ends.
- **Korean subsidiaries:** Confirm by phone any payment email posing as head office or partners.

## References

- JETRO, Personal data leak from contractor server (2026.12.28): https://www.jetro.go.jp/news/announcement/2026/91f00e0185a5b19a.html
- Daily Secu, JETRO hack leaks data of 6,358 companies (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210560

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
