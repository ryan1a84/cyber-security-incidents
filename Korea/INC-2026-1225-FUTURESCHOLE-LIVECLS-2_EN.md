# [Incident Record] FutureSchole (퓨쳐스콜레) (LiveClass, second breach)

> Summary: Name, email, mobile and profile image URL of some members; scale undisclosed. Block on an internal-only operations function bypassed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-FUTURESCHOLE-LIVECLS-2 |
| Target | FutureSchole (퓨쳐스콜레) (LiveClass, second breach) |
| Category | Domestic |
| Occurred | 12.23 |
| Disclosed | 12.25 |
| Type | Bypass of block on internal function |
| Damage | Name, email, mobile and profile image URL of some members; scale undisclosed |
| Cause | Block on an internal-only operations function bypassed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.23 06:07–09:53: Member data was read for 3 hours 46 minutes. It was blocked at 09:55. [Reported]
- The company said no passwords, card or account numbers leaked. It reported to KISA and emailed members. [Reported]
- The route differs from the September breach (INC-2026-0921-FUTURESCHOLE-LIVECLS). [Reported]

## 2. Attack Techniques

- The attacker first failed for five hours on normal routes, from about 01:00. [Reported] ([NBN TV, FutureSchole's LiveClass breached again after September (2026.12.25)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029730))
- It then bypassed the block on an operations function meant only for internal systems. How is undisclosed. [Reported] ([NBN TV, FutureSchole's LiveClass breached again after September (2026.12.25)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029730))
- The company moved from a blocklist to an allowlist for outside requests and put MFA on internal functions. [Reported] ([NBN TV, FutureSchole's LiveClass breached again after September (2026.12.25)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029730))
- Where we looked: NBN TV report.

## 3. Prevention Checkpoints

- **Internal functions:** Separate the network so outside routes cannot reach them, and authenticate every call.
- **Request handling:** Let only allowed paths through instead of using a blocklist.
- **Outside testing:** The 12.15 test found nothing. Include internal function bypass in the scope.

## References

- NBN TV, FutureSchole's LiveClass breached again after September (2026.12.25): https://www.nbntv.co.kr/news/articleView.html?idxno=4029730

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
