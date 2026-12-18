# [Incident Record] Ymirlink (email delivery SaaS, Japan)

> Summary: About 47.86 million cumulative recipient records of client companies. Staff login credentials stolen via a program vulnerability, then the DB exfiltrated.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1019-YMIRLINK |
| Target | Ymirlink (email delivery SaaS, Japan) |
| Category | Overseas |
| Occurred | 10.16 (detected) |
| Disclosed | 10.19 |
| Type | Supply chain |
| Damage | About 47.86 million cumulative recipient records of client companies |
| Cause | Staff login credentials stolen via a program vulnerability, then the DB exfiltrated |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Ymirlink, operator of the email delivery service "Cuenote FC," confirmed unauthorized access early on October 16 and disclosed it on October 19 [Official].
- The estimate changed from about 9 million records (10.22) to 51.62 million (11.2) to 47.86 million cumulative recipients (third report, 11.11) [Reported].

## 2. Attack Techniques

- A program vulnerability was exploited to steal the service login credentials of support and quality control staff. [Official] ([ScanNetSecurity, Unauthorized access to Ymirlink's email delivery service, 47,864,147 cumulative recipient records leaked (2026.11.20)](https://scan.netsecurity.ne.jp/article/2026/11/20/56860.html))
- A malicious program was installed and data exported from the DB. [Official] ([ScanNetSecurity, Unauthorized access to Ymirlink's email delivery service, 47,864,147 cumulative recipient records leaked (2026.11.20)](https://scan.netsecurity.ne.jp/article/2026/11/20/56860.html))
- The stolen staff login credentials were also tried for authentication on other systems. [Official] ([ScanNetSecurity, Unauthorized access to Ymirlink's email delivery service, 47,864,147 cumulative recipient records leaked (2026.11.20)](https://scan.netsecurity.ne.jp/article/2026/11/20/56860.html))

## 3. Prevention Checkpoints

- **Delivery system patching:** Set deadlines for patching vulnerabilities on customer-facing delivery servers. (based on inferred path)
- **Staff accounts:** Apply MFA to support and quality control accounts and prevent the same credentials from being used on other systems.
- **Exfiltration detection:** Detect bulk exports from the delivery DB.

## References

- ScanNetSecurity, Unauthorized access to Ymirlink's email delivery service, 47,864,147 cumulative recipient records leaked (2026.11.20): https://scan.netsecurity.ne.jp/article/2026/11/20/56860.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
