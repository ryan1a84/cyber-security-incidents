# [Incident Record] LOT Polish Airlines (Poland)

> Summary: Some data downloaded (items and scale undisclosed). Abuse of login credentials obtained from a claims-handling outsourced processor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1212-LOT-POLISH-AIRLINES |
| Target | LOT Polish Airlines (Poland) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.12 |
| Type | Data leak |
| Damage | Some data downloaded (items and scale undisclosed) |
| Cause | Abuse of login credentials obtained from a claims-handling outsourced processor |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- LOT's parent company PGL announced on December 12 (Sat) that its claims-handling outsourced processor had been attacked and some LOT data had leaked [Official].
- It said the incident was unrelated to incidents at other airlines [Official].

## 2. Attack Techniques

- The attacker accessed some LOT data using login credentials obtained from the claims-handling outsourced processor and downloaded some data before being blocked. [Official] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))
- The leaked items and scale were not disclosed. How the outsourced processor was breached is also undisclosed. [Reported] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))

## 3. Prevention Checkpoints

- **Outsourced processor accounts:** Apply MFA and access IP restrictions to claims-handling outsourced processor accounts, and limit query scope to the cases they handle.
- **Bulk downloads:** Detect bulk downloads by outsourced processor accounts and block them immediately.

## References

- SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12.14): https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
