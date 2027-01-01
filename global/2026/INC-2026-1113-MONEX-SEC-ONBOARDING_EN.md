# [Incident Record] Monex Securities (account opening system outsourced processor, Japan)

> Summary: Possible leak of identity verification document images, scale undisclosed. Unauthorized access to an account opening system run by an outside outsourced processor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1113-MONEX-SEC-ONBOARDING |
| Target | Monex Securities (account opening system outsourced processor, Japan) |
| Category | Overseas |
| Occurred | 10.18 (confirmed by outsourced processor) |
| Disclosed | 11.13 |
| Type | Data leak |
| Damage | Possible leak of identity verification document images, scale undisclosed |
| Cause | Unauthorized access to an account opening system run by an outside outsourced processor |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On November 13, Monex Securities announced that identity verification document images may have leaked from part of its account opening system [Official].
- The system is operated and managed by an outside outsourced processor [Reported].

## 2. Attack Techniques

- The outsourced processor confirmed a third party's access attempt on October 18, and Monex cut external access and halted some account openings the next day. [Official] ([ScanNetSecurity, Monex Securities: possible leak of identity verification document image data from account opening system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/24/56881.html))
- The number of affected records and the intrusion method were not disclosed. [Reported] ([ScanNetSecurity, Monex Securities: possible leak of identity verification document image data from account opening system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/24/56881.html))

## 3. Prevention Checkpoints

- **Outsourced system:** Check the external exposure points and access accounts of outsourced systems entrusted with ID document images.
- **Image retention:** Keep ID document images only briefly after identity verification is complete, then delete them.

## References

- ScanNetSecurity, Monex Securities: possible leak of identity verification document image data from account opening system (2026.11.24): https://scan.netsecurity.ne.jp/article/2026/11/24/56881.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
