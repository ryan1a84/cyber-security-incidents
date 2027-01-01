# [Incident Record] Seibu HD and Seibu Prince Hotels (SEIBU PRINCE CLUB, Japan)

> Summary: About 2.86 million members, including PASMO numbers. Direct external access to an app-only member lookup function.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-SEIBU-PRINCE-CLUB |
| Target | Seibu HD and Seibu Prince Hotels (SEIBU PRINCE CLUB, Japan) |
| Category | Overseas |
| Occurred | 11.19–12.1 |
| Disclosed | 12.7 |
| Type | Data leak |
| Damage | About 2.86 million members, including PASMO numbers |
| Cause | Direct external access to an app-only member lookup function |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- On December 7, Seibu Holdings and Seibu Prince Hotels announced a leak of data of about 2.86 million SEIBU PRINCE CLUB members [Official].
- The attacker directly called, from outside the app, the lookup function the app uses to display member information [Official]. It is an instructive case of an exposed API.
- The breach of an outsourced booking system (about 1,800 bookings) is in the separate record INC-2026-1217-SEIBU-PRINCE-BOOKING [Official].

## 2. Attack Techniques

- From November 19 to December 1, a third party repeatedly accessed the member information lookup function of the 'Seibu Prince Global Rewards' app directly from outside, without going through the app. [Official] ([ScanNetSecurity, Seibu "SEIBU PRINCE CLUB": personal data of about 2.86 million members leaked (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html))
- The company did not explain the specific method, such as whether it was an API authentication flaw. [Official] ([ScanNetSecurity, Seibu "SEIBU PRINCE CLUB": personal data of about 2.86 million members leaked (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html))
- The app-only lookup function appears to have been structured so that it could not filter out calls from outside the app. [Inferred] ([ScanNetSecurity, Seibu "SEIBU PRINCE CLUB": personal data of about 2.86 million members leaked (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html))
- On December 4 the company noticed suspicious access to the 'interests/preferences' field of the web My Page and stopped registration, changes and deletion, then suspended the app's member lookup call function. [Official] ([ScanNetSecurity, Seibu "SEIBU PRINCE CLUB": personal data of about 2.86 million members leaked (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html))
- Customer numbers (including family), names, dates of birth, gender, marital status, addresses, phone numbers, emails, points balances and PASMO numbers (Japan residents) etc. were leaked; passwords and card numbers were not. [Official] ([ScanNetSecurity, Seibu "SEIBU PRINCE CLUB": personal data of about 2.86 million members leaked (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html))
- Because of this incident, PASMO suspended its card-to-Android transfer function. [Reported] ([ScanNetSecurity, December 2026 data leak incidents, article list by cause: unauthorized access (2026.12)](https://scan.netsecurity.ne.jp/special/3359/202612/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9))

## 3. Prevention Checkpoints

- **App-only APIs:** Even for member lookup APIs called only from the app, verify the session/token and member ownership on the server. (based on inferred path)
- **Repeated lookup detection:** Catch patterns of repeated calls cycling through member numbers with rate limits and detection rules. (based on inferred path)
- **Linked identifiers:** Mask externally linked identifiers such as PASMO numbers in lookup responses.

## References

- ScanNetSecurity, Seibu "SEIBU PRINCE CLUB": personal data of about 2.86 million members leaked (2026.12.14): https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html
- ScanNetSecurity, December 2026 data leak incidents, article list by cause: unauthorized access (2026.12.15): https://scan.netsecurity.ne.jp/special/3359/202612/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
