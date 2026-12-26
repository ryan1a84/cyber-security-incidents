# [Incident Record] Electricity and Gas Market Surveillance Commission (Dentorinet reporting system, Japan)

> Summary: Reporting site for power and gas retailers taken down; leak under review. Unauthorized access to the commission website, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1028-EGC-DENTORINET |
| Target | Electricity and Gas Market Surveillance Commission (Dentorinet reporting system, Japan) |
| Category | Overseas |
| Occurred | 10.27 |
| Disclosed | 10.28 |
| Type | Data leak |
| Damage | Reporting site for power and gas retailers taken down; leak under review |
| Cause | Unauthorized access to the commission website, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The commission's website was accessed without authorization early on October 27; it was confirmed on October 28 and METI announced it the same day. [Reported]
- Dentorinet, where retailers report power and gas transactions, was taken down. Whether data leaked was still being checked. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([ScanNetSecurity, unauthorized access to the EGC website (Japanese) (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/09/56702.html))
- Where we looked: ScanNetSecurity, Business+IT. The METI release and a December 22 follow-up report could not be opened.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until findings are published, change reporting system passwords and watch for mail posing as the commission.
- **Separate contact data:** Store company contact details away from the public website.

## References

- ScanNetSecurity, unauthorized access to the EGC website (Japanese) (2026.11.09): https://scan.netsecurity.ne.jp/article/2026/11/09/56702.html
- Business+IT, unauthorized access to the EGC site (Japanese) (2026.10): https://www.sbbit.jp/article/cont1/187889

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
