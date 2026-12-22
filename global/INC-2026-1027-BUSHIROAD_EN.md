# [Incident Record] Bushiroad (BanG Dream! Our Notes, Japan)

> Summary: About 13,000 people. Breach of a development outsourced processor's system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1027-BUSHIROAD |
| Target | Bushiroad (BanG Dream! Our Notes, Japan) |
| Category | Overseas Game Company |
| Occurred | 10.27 |
| Disclosed | 10.27 |
| Type | - |
| Damage | About 13,000 people |
| Cause | Breach of a development outsourced processor's system |
| Impact Scale | - |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Bushiroad: development outsourced processor

## 2. Attack Techniques

- The cause was a "management deficiency" at the development outsourced processor, which the company said the processor has corrected. [Official] ([GameBusiness.jp, Unauthorized access at Bushiroad BanG Dream! Our Notes outsourced processor (2026.10.29)](https://www.gamebusiness.jp/article/2026/10/29/28490.html))
- The breached environment was the processor's environment holding CBT data and customer support inquiry data. [Official] ([GameBusiness.jp, Unauthorized access at Bushiroad BanG Dream! Our Notes outsourced processor (2026.10.29)](https://www.gamebusiness.jp/article/2026/10/29/28490.html))
- Affected were data of CBT applicants from 2026.6.25–6.29 and inquirers from 9.24–10.14. [Official] ([GameBusiness.jp, Unauthorized access at Bushiroad BanG Dream! Our Notes outsourced processor (2026.10.29)](https://www.gamebusiness.jp/article/2026/10/29/28490.html))
- IP addresses, device information and player IDs were included, but the company said player IDs alone cannot be used to take over accounts. [Official] ([GameBusiness.jp, Unauthorized access at Bushiroad BanG Dream! Our Notes outsourced processor (2026.10.29)](https://www.gamebusiness.jp/article/2026/10/29/28490.html))

## 3. Prevention Checkpoints

- **Development outsourced processor environment:** Regularly review access control over CBT and inquiry data held by the processor.
- **CBT application data:** Delete applicant data in the processor's environment once the CBT ends.

## References

- GameBusiness.jp, Unauthorized access at Bushiroad BanG Dream! Our Notes outsourced processor (2026.10.29): https://www.gamebusiness.jp/article/2026/10/29/28490.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
