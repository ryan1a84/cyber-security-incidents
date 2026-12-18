# [Incident Record] Wasabi (株式会社ワサビ, Japan)

> Summary: MySQL and Redis on a development environment machine were exposed externally; data was stolen and deleted, then a ransom note left. Docker settings and a router malfunction were the cause.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0707-WASABI-DEV-ENV |
| Target | Wasabi (株式会社ワサビ, Japan) |
| Category | Overseas |
| Occurred | 7.4 |
| Disclosed | 7.7 |
| Type | Data leak |
| Damage | Development DB data stolen and deleted, ransom note |
| Cause | Development DB exposed externally due to Docker settings and a router malfunction |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japan's Wasabi announced unauthorized access to a development environment machine on July 7 [Official].
- On July 4 there was external access to the MySQL DB and Redis cache server on a development machine; data was stolen and deleted, and a ransom note was left.
- The cause was summarized as Docker settings and a router malfunction. It is the type of automated attack targeting exposed development DBs.

## 2. Attack Techniques

- On July 4 there was illegal external access to MySQL and Redis on a development environment machine. [Official] ([ScanNetSecurity, Caused by Docker settings and router malfunction: unauthorized access to Wasabi's development environment machine (2026.07)](https://scan.netsecurity.ne.jp/article/2026/07/24/55772.html))
- DB data was extracted and deleted, and a message demanding ransom was left. [Official] ([ScanNetSecurity, Caused by Docker settings and router malfunction: unauthorized access to Wasabi's development environment machine (2026.07)](https://scan.netsecurity.ne.jp/article/2026/07/24/55772.html))
- The cause was reported as Docker settings and a router malfunction. How the two factors combined to cause external exposure was not detailed in the article. [Reported] ([ScanNetSecurity, Caused by Docker settings and router malfunction: unauthorized access to Wasabi's development environment machine (2026.07)](https://scan.netsecurity.ne.jp/article/2026/07/24/55772.html))
- It appears that Docker bypassed host firewall rules when opening ports, and the router malfunction let those ports reach the internet. [Inferred]

## 3. Prevention Checkpoints

- **Development DB exposure:** Bind Docker ports on development machines to 127.0.0.1 only, and always require authentication on MySQL and Redis. (based on inferred path)
- **External checks:** Periodically port-scan the office public IP from outside to find open DB/cache ports.
- **Development data:** Do not put real customer data in development environments, and keep separate backups.

## References

- ScanNetSecurity, Caused by Docker settings and router malfunction: unauthorized access to Wasabi's development environment machine (2026.7.24): https://scan.netsecurity.ne.jp/article/2026/07/24/55772.html
- ScanNetSecurity, List of July 2026 ransomware articles (2026.7): https://scan.netsecurity.ne.jp/special/3308/202607/%E3%83%A9%E3%83%B3%E3%82%B5%E3%83%A0%E3%82%A6%E3%82%A7%E3%82%A2

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
