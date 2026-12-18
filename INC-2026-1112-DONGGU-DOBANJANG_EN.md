# [Incident Record] Dong-gu, Jeonnam-Gwangju Integrated Special City (전남광주통합특별시 동구) (Uri Dongne do-Banjang app (우리동네 do반장 앱))

> Summary: Names, phone numbers, nicknames and point histories of 2,101 users. After a feature update, the admin menu was exposed to ordinary users.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1112-DONGGU-DOBANJANG |
| Target | Dong-gu, Jeonnam-Gwangju Integrated Special City (Uri Dongne do-Banjang app) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.12 |
| Type | Admin menu exposure (insufficient access control) |
| Damage | Names, phone numbers, nicknames and point histories of 2,101 users |
| Cause | After a feature update, the admin menu was exposed to ordinary users |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.5: Dong-gu was notified of the leak by the Jeonnam-Gwangju Integrated Special City Cyber Incident Response Center. [Reported]
- 11.12: It said it had found that 6 files containing names, phone numbers, nicknames and point accrual histories of 2,101 app users had been downloaded. [Reported]
- 11.12: It hid the admin menu from ordinary users, reported to the Personal Information Protection Commission (PIPC), and notified users by text message. [Reported]

## 2. Attack Techniques

- When the outsourced developer updated features, the admin-mode menu was exposed to ordinary users, and the developer did not catch it. [Reported] ([Yonhap News (연합뉴스) (republished by Supple), Personal data of 2,101 leaked from Jeonnam-Gwangju Dong-gu community app (2026.11.12)](https://supple.kr/news/cmwdb4t24sqk2al9prnjxoc03))
- 6 personal data files were downloaded through the exposed menu, and the local government's Cyber Incident Response Center detected and reported it. [Reported] ([Yonhap News (republished by Supple), Personal data of 2,101 leaked from Jeonnam-Gwangju Dong-gu community app (2026.11.12)](https://supple.kr/news/cmwdb4t24sqk2al9prnjxoc03))

## 3. Prevention Checkpoints

- **Outsourced apps:** Before release, run per-role screen and API access tests, and fix admin functions to verify roles on the server.
- **Local governments:** Add a reason field plus per-download logging and alerts to bulk personal data download functions so abnormal downloads are caught right away.
- **Local governments:** State in outsourcing contracts the duty to run security checks on updates and the liability for incidents.

## References

- Yonhap News (republished by Supple), Personal data of 2,101 leaked from Jeonnam-Gwangju Dong-gu community app (2026.11.12): https://supple.kr/news/cmwdb4t24sqk2al9prnjxoc03

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
