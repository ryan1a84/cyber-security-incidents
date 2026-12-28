# [Incident Record] A Twosome Place (투썸플레이스) (via LG CNS HR support service G-CSS)

> Summary: Current and former staff: resident numbers, salary and bonus records and more; scale undisclosed. Illegal access to the vendor support service; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1227-LGCNS-GCSS-TWOSOME |
| Target | A Twosome Place (투썸플레이스) (via LG CNS HR support service G-CSS) |
| Category | Domestic |
| Occurred | 12.19 |
| Disclosed | 12.27 |
| Type | Supply chain (vendor) |
| Damage | Current and former staff: resident numbers, salary and bonus records and more; scale undisclosed |
| Cause | Illegal access to the vendor support service; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.19 about 19:14: LG CNS detected illegal access to its G-CSS support service and reported it to KISA. [Reported]
- 12.25 about 09:16: Twosome Place learned of the leak from an LG CNS email, six days after detection. [Reported]
- 12.27: Twosome Place posted a notice. It reported to the PIPC and KISA. [Reported]
- Addresses, contacts, family birth dates, career and attendance records are included. Items differ by person. [Reported]

## 2. Attack Techniques

- The breached system was the support service for the HR system run by the vendor. The method and flaw type are undisclosed. [Reported] ([Daily Secu, LG CNS support system hacked (2026.12.28)](https://www.dailysecu.com/news/articleView.html?idxno=210533))
- Where we looked: Daily Secu, today-leaked. The Twosome Place notice did not open.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Find and delete payroll files and screenshots left in support tickets.
- **Contracts:** Require vendors to notify you within 24 hours of finding a breach.

## References

- Daily Secu, LG CNS support system hacked (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210533
- today-leaked, Twosome Place leak summary (2026.12.27, citing the company notice): https://today-leaked.web.app/breach/twosome-lgcns-2026-12/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
