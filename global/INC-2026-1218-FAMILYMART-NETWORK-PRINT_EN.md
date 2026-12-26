# [Incident Record] FamilyMart and Sharp Marketing Japan (convenience store print app, Japan)

> Summary: 365,303 print jobs: print numbers and first-page thumbnails possibly leaked. Unauthorized access to app servers, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-FAMILYMART-NETWORK-PRINT |
| Target | FamilyMart and Sharp Marketing Japan (convenience store print app, Japan) |
| Category | Overseas |
| Occurred | 12.16 detected |
| Disclosed | 12.18 |
| Type | Data leak |
| Damage | 365,303 print jobs: print numbers and first-page thumbnails possibly leaked |
| Cause | Unauthorized access to app servers, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Abnormal access to servers of the Famima Network Print app was detected early on December 16. Evidence of data acquisition was confirmed on December 17 and the app was suspended. [Official]
- Print numbers and first-page thumbnails of 365,303 jobs uploaded from November 30 to December 16 are affected. The app does not collect names, contacts or payment data, but document content may be visible in the thumbnails. [Official]

## 2. Attack Techniques

- The companies said they will strengthen authentication, authorization and communication controls. [Official] ([FamilyMart notice (2026.12)](https://www.family.co.jp/info/info_20261218.html))
- The intrusion method and vulnerability type are undisclosed. [Official] ([FamilyMart notice (2026.12)](https://www.family.co.jp/info/info_20261218.html))
- Where we looked: FamilyMart notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** File drop services should check ownership, not just a print number, before returning data.
- **Delete thumbnails fast:** Erase files and thumbnails as soon as printing is done or the deadline passes.
- **Guide users:** Tell users who uploaded ID or contract files what to do for each document type.

## References

- FamilyMart notice (2026.12.18): https://www.family.co.jp/info/info_20261218.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
