# [Incident Record] Pizza Hut Japan (online ordering system, Japan)

> Summary: 4,074,382 records of IDs, emails and phones; 14,570 with last four card digits and expiry. A payment API flaw was exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1023-PIZZA-HUT-JAPAN |
| Target | Pizza Hut Japan (online ordering system, Japan) |
| Category | Overseas |
| Occurred | 10.19 |
| Disclosed | 10.23 |
| Type | Data leak |
| Damage | 4,074,382 records of IDs, emails and phones; 14,570 with last four card digits and expiry |
| Cause | A payment API flaw was exploited |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 10.19: Unauthorized access took place. It was first disclosed on 10.23, and the 12.16 second report fixed the count. [Reported]
- Deleted customers' records and login session tokens are included. Records may not equal people. [Reported]
- No full card numbers or security codes were included. [Reported]

## 2. Attack Techniques

- Attackers exploited a flaw in the payment API that passes payment data between systems. The type is undisclosed. [Reported] ([IT Trend, Pizza Hut second report, 4,074,382 records (2026.12)](https://it-trend.jp/news/01-399))
- By 10.21 the company blocked the attacking IP, voided session tokens and fixed the flaw. [Reported] ([IT Trend, Pizza Hut second report, 4,074,382 records (2026.12)](https://it-trend.jp/news/01-399))
- Where we looked: IT Trend, K-tai Watch (title only). The company notice was not read.

## 3. Prevention Checkpoints

- **Payment API:** Check on the server that it returns only the caller's own orders. (based on the inferred path)
- **Session tokens:** Store hashes, not the raw tokens.

## References

- IT Trend, Pizza Hut second report, 4,074,382 records (2026.12): https://it-trend.jp/news/01-399
- K-tai Watch, about 4.07 million Pizza Hut records leaked (2026.12): https://k-tai.watch.impress.co.jp/docs/news/2165706.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
