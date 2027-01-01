# [Incident Record] Yurikamome (Tokyo waterfront transit, website inquiries, Japan)

> Summary: 3,137 inquiries: names, emails, contents possibly viewed; no confirmed leak. A flaw in the website management system was exploited; product undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-YURIKAMOME |
| Target | Yurikamome (Tokyo waterfront transit, website inquiries, Japan) |
| Category | Overseas |
| Occurred | found 12.25 |
| Disclosed | 12.29 |
| Type | Data leak |
| Damage | 3,137 inquiries: names, emails, contents possibly viewed; no confirmed leak |
| Cause | A flaw in the website management system was exploited; product undisclosed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.22: The CMS developer disclosed the flaw. [Official]
- 12.25: The maintenance firm found traces of suspicious access and cut off the inquiry page. [Official]
- 12.29: It was announced. Inquiries since 2019.7.29 are covered; no log of outside transfer was found. [Official]

## 2. Attack Techniques

- The company said it had the latest patches but was breached through a CMS flaw. The CVE is undisclosed. [Official] ([Yurikamome, unauthorized access notice (Japanese) (2026.12.29)](https://www.yurikamome.co.jp/company/news/e5bcf34f8b744a8955f78788dd5e833d_1.pdf))
- Where we looked: Yurikamome notice.

## 3. Prevention Checkpoints

- **Check around patching:** When a flaw is disclosed, review logs from the preceding days as well as patching.
- **Inquiry retention:** Do not keep seven years of inquiries; delete them on a schedule.

## References

- Yurikamome, unauthorized access notice (Japanese) (2026.12.29): https://www.yurikamome.co.jp/company/news/e5bcf34f8b744a8955f78788dd5e833d_1.pdf

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
