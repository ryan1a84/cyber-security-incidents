# [Incident Record] Shareful (short-term work matching, Japan)

> Summary: Possible leak of up to about 7.5 million personal data records. Unauthorized access to internal management system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-SHAREFUL |
| Target | Shareful (short-term work matching, Japan) |
| Category | Overseas |
| Occurred | Around 23:30 on 11.4 (detected 11.5) |
| Disclosed | 11.9 |
| Type | Data leak |
| Damage | Possible leak of up to about 7.5 million personal data records |
| Cause | Unauthorized access to internal management system, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Short-term work matching service Shareful (シェアフル) disclosed unauthorized access to its internal management system on November 9 [Official].
- Up to about 7.5 million personal data records may have been leaked [Reported].

## 2. Attack Techniques

- Around 23:30 on November 4 an outside third party accessed the internal management system; it was detected around 9:45 the next day and blocked by 14:00. [Official] ([ScanNetSecurity, Unauthorized access to Shareful internal management system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/24/56873.html))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: ScanNetSecurity November incident list and articles.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking external access paths and admin accounts of the internal management system.
- **Night-time access:** Raise immediate alerts on management system access and bulk queries outside business hours.

## References

- ScanNetSecurity, Unauthorized access to Shareful internal management system (2026.11.24): https://scan.netsecurity.ne.jp/article/2026/11/24/56873.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
