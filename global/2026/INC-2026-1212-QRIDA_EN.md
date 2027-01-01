# [Incident Record] QRIDA (rural and industry grants, online applications, Queensland, Australia)

> Summary: 12 applicant profiles accessed. Attack on the online application portal; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1212-QRIDA |
| Target | QRIDA (rural and industry grants, online applications, Queensland, Australia) |
| Category | Overseas |
| Occurred | disclosed 12.12 |
| Disclosed | 12.12 |
| Type | Unauthorized access |
| Damage | 12 applicant profiles accessed |
| Cause | Attack on the online application portal; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- Twelve applicant profiles were accessed without authorization. All were contacted. [Reported]
- The portal was still offline on 12.29; paper applications are accepted. [Official]

## 2. Attack Techniques

- The intrusion method is undisclosed. [Official] ([Queensland Government, cyber response updates (2026.12.29)](https://www.cdsb.qld.gov.au/news/cyber-response))
- Where we looked: Queensland Government updates, ABC News.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Test whether the portal returns a profile for someone else's number.
- **Detection:** Cut a session as soon as it opens several applicants.

## References

- Queensland Government, cyber response updates (2026.12.29): https://www.cdsb.qld.gov.au/news/cyber-response
- ABC News, Victims' and witnesses' confidential information accessed (2026.12.12): https://www.abc.net.au/news/2026-12-12/victims-witnesses-information-accessed-justice-dept-scam/107492478

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
