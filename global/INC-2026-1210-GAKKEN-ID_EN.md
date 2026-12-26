# [Incident Record] Gakken Holdings (shared member ID Gakken ID, Japan)

> Summary: Up to 2,625,279 user records leaked, including minors. System vulnerability in portal site exploited, type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-GAKKEN-ID |
| Target | Gakken Holdings (shared member ID Gakken ID, Japan) |
| Category | Overseas |
| Occurred | 12.9 confirmed |
| Disclosed | 12.10 |
| Type | Data leak |
| Damage | Up to 2,625,279 user records leaked, including minors |
| Cause | System vulnerability in portal site exploited, type undisclosed |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Gakken Holdings confirmed on December 9 that customer data had leaked through unauthorized access to Gakken ID, the group's shared member ID, and announced on the 10th that related services were suspended. [Reported]
- Up to 2,625,279 records leaked, including those of minors. Besides name, address, phone, birth date, gender, email and Gakken ID, nicknames, family codes and cookie IDs were also found to be affected. [Reported]

## 2. Attack Techniques

- The attacker used a system vulnerability in the Gakken ID portal run by subsidiary Gakken Products Support. The flaw's name and type are undisclosed. [Reported] ([ScanNetSecurity, Gakken ID breach leaks up to 2,625,279 records (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/23/57135.html))
- Where we looked: ScanNetSecurity, Security NEXT.

## 3. Prevention Checkpoints

- **Shared ID checks:** Scan and patch an ID portal used by many services more often and earlier than ordinary sites.
- **Bulk lookup limits:** Set limits and alerts on member lookups to stop exports of millions of records midway.
- **Minors' data:** Store children's data and family codes apart from parent account data.

## References

- ScanNetSecurity, Gakken ID breach leaks up to 2,625,279 records (2026.12.23): https://scan.netsecurity.ne.jp/article/2026/12/23/57135.html
- Security NEXT, unauthorized access to Gakken group's shared ID (2026.12.24): https://www.security-next.com/194699

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
