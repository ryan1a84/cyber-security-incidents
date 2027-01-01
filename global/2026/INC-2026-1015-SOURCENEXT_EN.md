# [Incident Record] SourceNext (software sales, Japan)

> Summary: Up to about 22.52 million member records. Bulk queries abusing a member information lookup API.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1015-SOURCENEXT |
| Target | SourceNext (software sales, Japan) |
| Category | Overseas |
| Occurred | 10.9 |
| Disclosed | 10.15 |
| Type | Data leak |
| Damage | Up to about 22.52 million member records |
| Cause | Bulk queries abusing a member information lookup API |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Unauthorized access continued from around 10 a.m. on October 9; it was detected around 9 a.m. on October 13 and blocked at 1:36 p.m. It was disclosed on October 15 [Official].
- Up to 22,519,960 member records may have been taken [Reported].

## 2. Attack Techniques

- A third party accessed the member information management system and abused the member information lookup API to take registered customer data. [Official] ([ScanNetSecurity, Unauthorized access at SourceNext; 22,519,960 member records possibly leaked (2026.10.20)](https://scan.netsecurity.ne.jp/article/2026/10/20/56515.html))
- How the API was accessed (authentication bypass, credentials, etc.) has not been disclosed. [Reported] ([ScanNetSecurity, Unauthorized access at SourceNext; 22,519,960 member records possibly leaked (2026.10.20)](https://scan.netsecurity.ne.jp/article/2026/10/20/56515.html))
- Bulk queries appear to have continued for about 4 days until detection. [Inferred]

## 3. Prevention Checkpoints

- **Lookup API:** Add caller authorization checks and record-count limits to the member information lookup API.
- **Bulk query detection:** Block immediately when a single caller's member query volume exceeds normal.

## References

- ScanNetSecurity, Unauthorized access at SourceNext; 22,519,960 member records possibly leaked (2026.10.20): https://scan.netsecurity.ne.jp/article/2026/10/20/56515.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
