# [Incident Record] Network Japan (株式会社ネットワークジャパン, Japan)

> Summary: Customer management system DB deleted through unauthorized access, and a document demanding crypto ransom left behind. Possible loss or leak of personal data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0709-NETWORK-JAPAN |
| Target | Network Japan (株式会社ネットワークジャパン, Japan) |
| Category | Overseas |
| Occurred | 7.2 |
| Disclosed | 7.9 |
| Type | Ransomware |
| Damage | Customer management DB deleted; possible personal data leak |
| Cause | Unauthorized access to customer management system DB; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On July 9, Network Japan announced that personal data may have been lost or leaked due to unauthorized access to its customer management system (a ransomware matter) [Official].
- Around 2:38 a.m. on July 2, a third party accessed the customer management system DB, deleted the DB, and left a document demanding cryptocurrency in exchange for recovery.

## 2. Attack Techniques

- Around 2:38 a.m. on July 2, a third party illegally accessed the customer management system DB and deleted it. [Official] ([ScanNetSecurity, Ransomware attack on Network Japan (2026.07)](https://scan.netsecurity.ne.jp/article/2026/07/28/55796.html))
- A document demanding cryptocurrency in exchange for recovery was left behind. [Reported] ([ScanNetSecurity, Ransomware attack on Network Japan (2026.07)](https://scan.netsecurity.ne.jp/article/2026/07/28/55796.html))
- The number of affected records, ransom amount and intrusion method were not disclosed. [Reported] ([ScanNetSecurity, Ransomware attack on Network Japan (2026.07)](https://scan.netsecurity.ne.jp/article/2026/07/28/55796.html))
- Where we looked: ScanNetSecurity article and July ransomware list. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check whether the customer management DB is directly reachable from the internet and whether DB account passwords are defaults.
- **Backups:** Since this type deletes the DB and demands ransom, keep DB backups where they cannot be deleted from outside.

## References

- ScanNetSecurity, Ransomware attack on Network Japan; document demanding crypto assets in exchange for recovery planted (2026.7.28): https://scan.netsecurity.ne.jp/article/2026/07/28/55796.html
- ScanNetSecurity, List of July 2026 ransomware articles (2026.7): https://scan.netsecurity.ne.jp/special/3308/202607/%E3%83%A9%E3%83%B3%E3%82%B5%E3%83%A0%E3%82%A6%E3%82%A7%E3%82%A2

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
