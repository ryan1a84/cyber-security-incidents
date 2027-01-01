# [Incident Record] Mizuho Leasing (미즈호리스) (Japan)

> Summary: Unauthorized access to a system related to power generation business investment. No business impact, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0106-MIZUHO-LEASING |
| Target | Mizuho Leasing (Japan) |
| Category | Overseas |
| Occurred | 2025.12.14 |
| Disclosed | 1.6 |
| Type | Unauthorized access |
| Damage | Unauthorized access to power generation investment system, no business impact |
| Cause | External unauthorized access, intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japan's Mizuho Leasing announced on January 6 that there had been unauthorized access to a system related to power generation business investment [Official]. It said there was no business impact as of the announcement, and did not disclose the scope of the leak or the intrusion path.

## 2. Attack Techniques

- Unauthorized access to the system related to power generation business investment was confirmed on December 14, 2025. [Official] ([ScanNetSecurity, Unauthorized access to Mizuho Leasing system related to power generation business investment; no business impact at present (2026.1)](https://scan.netsecurity.ne.jp/article/2026/01/13/54395.html))
- It took about 3 weeks from confirmation to announcement, and it said there is currently no business impact. [Official] ([ScanNetSecurity, Unauthorized access to Mizuho Leasing system related to power generation business investment; no business impact at present (2026.1)](https://scan.netsecurity.ne.jp/article/2026/01/13/54395.html))
- The intrusion method and vulnerability type are undisclosed. Where we looked: ScanNetSecurity January unauthorized access list and articles (citing Mizuho Leasing's 1.6 announcement).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the external exposure points and account management of systems run separately by individual business units.
- **Data scope:** Inventory the counterparty and contract information in investment-related systems so the scope of a leak can be determined quickly.

## References

- ScanNetSecurity, Unauthorized access to Mizuho Leasing system related to power generation business investment; no business impact at present (2026.1): https://scan.netsecurity.ne.jp/article/2026/01/13/54395.html
- ScanNetSecurity, January 2026 data leak incidents by cause, article list: unauthorized access (2026.1): https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
