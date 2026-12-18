# [Incident Record] Yamada Denki (home renovation management system, Japan)

> Summary: Up to 3.5 million records of customer names, addresses and quotation information. Unauthorized access to the renovation management system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1113-YAMADA-DENKI-REFORM |
| Target | Yamada Denki (home renovation management system, Japan) |
| Category | Overseas |
| Occurred | Undisclosed (confirmed 11.12) |
| Disclosed | 11.13 |
| Type | Data leak |
| Damage | Up to 3.5 million records of customer names, addresses and quotation information |
| Cause | Unauthorized access to the renovation management system, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Electronics retailer Yamada Denki announced on November 13 unauthorized access to its renovation (home remodeling) management system [Official].
- Up to 3.5 million records of customer names, addresses, phone numbers, renovation history and quotation documents are within the affected scope [Reported].

## 2. Attack Techniques

- The company confirmed unauthorized access on November 12 and cut off external connections. [Official] ([ScanNetSecurity, Unauthorized access to Yamada Denki's renovation management system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/25/56893.html))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: ScanNetSecurity November incident list and article.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking externally reachable business systems and whether they are operated by an outsourced processor.
- **Bulk lookups:** Raise alerts on bulk lookups and exports of customer records.

## References

- ScanNetSecurity, Unauthorized access to Yamada Denki's renovation management system (2026.11.25): https://scan.netsecurity.ne.jp/article/2026/11/25/56893.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
