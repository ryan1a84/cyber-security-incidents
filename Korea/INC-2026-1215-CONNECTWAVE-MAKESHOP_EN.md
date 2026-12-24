# [Incident Record] ConnectWave (커넥트웨이브) (store builders MakeShop and Mysoho)

> Summary: Client ID, owner name, email, mobile, CI, DI and business number; scale undisclosed. Illegal outside access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-CONNECTWAVE-MAKESHOP |
| Target | ConnectWave (커넥트웨이브) (store builders MakeShop and Mysoho) |
| Category | Domestic |
| Occurred | 12.13 |
| Disclosed | 12.15 |
| Type | Unauthorized access |
| Damage | Client ID, owner name, email, mobile, CI, DI and business number; scale undisclosed |
| Cause | Illegal outside access; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.13: Illegal outside access was confirmed. [Reported]
- 12.15: MakeShop posted a notice. On 12.18 Mysoho posted one with the same date and the same seven items. [Reported]
- Member, order and payment data of individual stores and store admin passwords were said not to have leaked. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([GlobalE (글로벌E) report (2026.12.17)](https://www.globale.co.kr/news/articleView.html?idxno=42302))
- Where we looked: GlobalE (글로벌E) report, NBNTV (내외경제TV) report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Two services of one company were hit together. Start with the shared member DB and admin accounts.
- **Client stores:** Change admin passwords, turn on MFA and beware of impostors.

## References

- GlobalE (글로벌E) report (2026.12.17): https://www.globale.co.kr/news/articleView.html?idxno=42302
- NBNTV (내외경제TV) report (2026.12.18): https://www.nbntv.co.kr/news/articleView.html?idxno=4029361

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
