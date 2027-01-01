# [Incident Record] Queensland Health Learning On-Line (staff training platform, Australia)

> Summary: 29,267 staff names, payroll numbers and work emails. Staff training platform breached, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-QLD-HEALTH-LEARNING-ONLINE |
| Target | Queensland Health Learning On-Line (staff training platform, Australia) |
| Category | Overseas |
| Occurred | 12.21 detected |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | 29,267 staff names, payroll numbers and work emails |
| Cause | Staff training platform breached, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The breach of the hospital staff training platform was found on Dec 21 and disclosed by the state on Dec 23. [Official]
- 29,267 staff records held names, payroll numbers and work emails. The platform is separate from patient systems. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([Queensland Government, Cyber response (2026.12)](https://www.cdsb.qld.gov.au/news/cyber-response))
- Where we looked: Queensland Government.

## 3. Prevention Checkpoints

- **Cause undisclosed:** If the platform shares single sign-on, end sessions and review linked accounts.
- **Guard payroll changes:** Add identity checks to payroll account changes, as leaked names and payroll numbers help impersonation.

## References

- Queensland Government, Cyber response (2026.12.24): https://www.cdsb.qld.gov.au/news/cyber-response

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
