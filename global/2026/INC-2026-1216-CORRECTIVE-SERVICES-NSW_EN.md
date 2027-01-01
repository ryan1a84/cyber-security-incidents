# [Incident Record] Corrective Services NSW (Just Connect visit booking, Australia)

> Summary: About 550,000 unique records on current and former offenders. Unauthorized access to visit booking system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-CORRECTIVE-SERVICES-NSW |
| Target | Corrective Services NSW (Just Connect visit booking, Australia) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.16 |
| Type | Data leak |
| Damage | About 550,000 unique records on current and former offenders |
| Cause | Unauthorized access to visit booking system, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The state government said on Dec 16 that information on current and former offenders was accessed through the Just Connect visit booking system. [Official]
- About 550,000 unique records may be affected, not a head count, as one person can hold several numbers. No visitor, victim or staff data was involved. [Official]
- A major cyber incident was declared, and the system returned online with the affected elements disabled. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([NSW Government, Corrective Services NSW cyber security update (2026.12)](https://www.nsw.gov.au/ministerial-releases/corrective-services-nsw-cyber-security-update))
- Where we looked: NSW Government, The Nightly.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Narrow the link so public booking screens cannot query the full offender register.
- **Limit ID enumeration:** Block accounts or IPs that query offender numbers in sequence.

## References

- NSW Government, Corrective Services NSW cyber security update (2026.12.16): https://www.nsw.gov.au/ministerial-releases/corrective-services-nsw-cyber-security-update
- The Nightly, Listed: every Aussie company targeted by hacks (2026.12): https://thenightly.com.au/australia/listed-every-aussie-company-targeted-by-hacks-c-23282109

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
