# [Incident Record] Nitori (furniture and household goods, Japan)

> Summary: Up to about 37.62 million records of individual and corporate members. Unauthorized access to a management system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-NITORI |
| Target | Nitori (furniture and household goods, Japan) |
| Category | Overseas |
| Occurred | 11.6 (detected; earlier access possible) |
| Disclosed | 11.9 |
| Type | Data leak |
| Damage | Up to about 37.62 million records of individual and corporate members |
| Cause | Unauthorized access to a management system; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On November 6 the company confirmed unauthorized third-party access to a management system and disclosed it on November 9 [Official].
- Up to about 37.62 million records of individual and corporate member information may have been exfiltrated. The investigation also found possible access before November 6 [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The company only said the data was on a server of a system it manages. [Reported] ([ScanNetSecurity, Unauthorized access at Nitori Holdings; up to 37.62 million records of personal data leaked (2026.11.24)](https://scan.netsecurity.ne.jp/article/2026/11/24/56874.html))
- Where we looked: ScanNetSecurity report (based on the Nitori Holdings announcement).

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review management paths and accounts that reach the member DB server.
- **Bulk exfiltration:** Set criteria to detect bulk lookups and exports of the member DB.

## References

- ScanNetSecurity, Unauthorized access at Nitori Holdings; up to 37.62 million records of personal data leaked (2026.11.24): https://scan.netsecurity.ne.jp/article/2026/11/24/56874.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
