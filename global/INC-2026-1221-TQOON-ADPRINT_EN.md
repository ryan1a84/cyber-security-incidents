# [Incident Record] Tqoon (ADPRINT, makumaku and other print shopping sites, Japan)

> Summary: Up to 565,000 people: names, addresses, orders and readable passwords. Website software flaw exploited; an old password field had been left behind.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-TQOON-ADPRINT |
| Target | Tqoon (ADPRINT, makumaku and other print shopping sites, Japan) |
| Category | Overseas |
| Occurred | 12.14 |
| Disclosed | 12.21 |
| Type | Data leak |
| Damage | Up to 565,000 people: names, addresses, orders and readable passwords |
| Cause | Website software flaw exploited; an old password field had been left behind |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The unauthorized access took place early on December 14, and staff found it that morning after noticing a server anomaly. [Official]
- Up to 565,000 users of ADPRINT, makumaku and other sites are affected. Names, addresses, phones, emails, orders and passwords leaked, including for orders placed through Yahoo! Shopping and ASKUL. [Official]
- Card data is limited to 12 of 16 digits for eight people who registered in 2016. The company invalidated all passwords on the affected sites. [Official]

## 2. Attack Techniques

- The attacker exploited a vulnerability in the website software. The company has not said what kind. [Official] ([Tqoon, special notice page on the personal data leak (2026.12)](https://notice.tqoon.jp/))
- An old password field was not removed during a system change, so member passwords remained in readable form. [Official] ([Tqoon, special notice page on the personal data leak (2026.12)](https://notice.tqoon.jp/))
- Where we looked: Tqoon notice page.

## 3. Prevention Checkpoints

- **Clean up after migration:** Add a step to every migration that checks old tables and columns for passwords and deletes them.
- **Split databases by site:** Separate database accounts and rights by site so one flaw cannot read every shop's customers.
- **Test web code:** Run regular penetration tests on public code, including order and quote upload pages.

## References

- Tqoon, special notice page on the personal data leak (2026.12.21): https://notice.tqoon.jp/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
