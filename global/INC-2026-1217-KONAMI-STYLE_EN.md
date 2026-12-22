# [Incident Record] KONAMI (official store Konami Style, Japan)

> Summary: Possible leak of up to about 2.24M customer registrations, about 6M delivery records and some game digital codes. Unauthorized outside access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-KONAMI-STYLE |
| Target | KONAMI (official store Konami Style, Japan) |
| Category | Overseas Game Company |
| Occurred | 12.16 |
| Disclosed | 12.17 |
| Type | Unauthorized outside access |
| Damage | Up to about 2.24M registrations and about 6M delivery records; some game digital codes |
| Cause | Unauthorized outside access to the online store; path under investigation |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-23 |

## 1. Incident Overview

- 12.16: Konami Style received unauthorized outside access. The same day access was blocked and the service stopped. [Reported]
- 12.17: Konami Digital Entertainment announced it and reported to Japan's Personal Information Protection Commission. [Reported]
- Affected: up to about 2.24M registrations from 2003.7.24 to 2026.12.16 (name, date of birth, phone, address, email, purchase history, login ID), about 6M delivery records, and some PC and DLC digital codes. Passwords and card data were said not to be included. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. The company said it is investigating the cause and scope. [Reported] ([ScanNetSecurity, コナミスタイルに不正アクセス、約23年分の登録情報が最大約224万件流出のおそれ (2026.12.23)](https://scan.netsecurity.ne.jp/article/2026/12/23/57138.html))
- Where we looked: ScanNetSecurity, techno-edge and Beebom reports. The Konami notice itself (konami.com) would not open.

## 3. Prevention Checkpoints

- **Cause undisclosed:** 23 years of registrations sat in one place. Separate or delete data of long-inactive members.
- **Digital codes:** Encrypt sold game codes on issue and keep the ability to revoke and reissue them in bulk after a leak.

## References

- ScanNetSecurity, コナミスタイルに不正アクセス、約23年分の登録情報が最大約224万件流出のおそれ (2026.12.23): https://scan.netsecurity.ne.jp/article/2026/12/23/57138.html
- techno-edge, コナミスタイルに不正アクセス、約23年分の登録情報が最大約224万件流出のおそれ 配送情報は延べ約600万件 (2026.12.18): https://www.techno-edge.net/article/2026/12/18/6067.html
- KONAMI notice (2026.12.17, would not open): https://www.konami.com/games/corporate/ja/news/notice/20261217/

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
