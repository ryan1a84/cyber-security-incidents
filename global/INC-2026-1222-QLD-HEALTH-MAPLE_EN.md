# [Incident Record] Queensland Health MAPLE (third-party licensing platform, Australia)

> Summary: Licensing data of 28,965 people and 6,841 businesses. Vendor-run platform accessed without authorization, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-QLD-HEALTH-MAPLE |
| Target | Queensland Health MAPLE (third-party licensing platform, Australia) |
| Category | Overseas |
| Occurred | 12.7-12.10 |
| Disclosed | 12.22 |
| Type | Data leak |
| Damage | Licensing data of 28,965 people and 6,841 businesses |
| Cause | Vendor-run platform accessed without authorization, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The state disclosed on Dec 22 that MAPLE, a licensing platform run by a third party, was accessed on Dec 7-10. [Official]
- Names, birth dates, addresses, phones, emails and licence details were exposed, with no patient records. It was first rated low-level, then revised. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([Queensland Government, Cyber response (2026.12)](https://www.cdsb.qld.gov.au/news/cyber-response))
- Where we looked: Queensland Government.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Obtain the vendor platform logs directly and recheck what was viewed or taken.
- **Severity review rule:** Assume exposure for systems with personal data even if the vendor calls the incident minor.

## References

- Queensland Government, Cyber response (2026.12.24): https://www.cdsb.qld.gov.au/news/cyber-response

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
