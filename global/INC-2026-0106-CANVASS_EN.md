# [Incident Record] Canvass (カンバス) (Japan)

> Summary: Ransomware on authentication server halted access to customer My Page. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0106-CANVASS |
| Target | Canvass (カンバス) (Japan) |
| Category | Overseas |
| Occurred | 1.6 |
| Disclosed | 1.6 |
| Type | Ransomware |
| Damage | Authentication server encrypted; customer My Page inaccessible |
| Cause | Ransomware infection of authentication server; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japan's Canvass (カンバス) announced that early on January 6 its authentication server was hit by a ransomware attack, making customer My Page inaccessible [Official]. On January 14 it restored the server for its authentication software [Official].

## 2. Attack Techniques

- Early on January 6 the company's authentication server was hit by a ransomware attack. [Official] ([ScanNetSecurity, My Page becomes inaccessible ~ ransomware attack on Canvass (2026.1)](https://scan.netsecurity.ne.jp/article/2026/01/23/54464.html))
- As a result, access to My Page was blocked. [Official] ([ScanNetSecurity, My Page becomes inaccessible ~ ransomware attack on Canvass (2026.1)](https://scan.netsecurity.ne.jp/article/2026/01/23/54464.html))
- An interim announcement was issued on January 9, and the server for the authentication software was restored on January 14. [Official] ([ScanNetSecurity, January 2026 data leak incidents, article list by cause: unauthorized access (2026.1)](https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9))
- The intrusion method and vulnerability type are undisclosed. Where we looked: ScanNetSecurity January unauthorized access list and article (citing Canvass's January 6 and 9 announcements).

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review remote access paths and administrator accounts that reach the authentication server.
- **Authentication server recovery:** Test procedures for quickly rebuilding the authentication server from separate offline backups and a standby server.

## References

- ScanNetSecurity, My Page becomes inaccessible ~ ransomware attack on Canvass (2026.1): https://scan.netsecurity.ne.jp/article/2026/01/23/54464.html
- ScanNetSecurity, January 2026 data leak incidents, article list by cause: unauthorized access (2026.1): https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
