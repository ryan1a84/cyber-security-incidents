# [Incident Record] Wizz Air (airline, Hungary)

> Summary: Customer emails and password hashes (number of people undisclosed). Illegal access, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-WIZZ-AIR |
| Target | Wizz Air (airline, Hungary) |
| Category | Overseas |
| Occurred | Detected 12.10 |
| Disclosed | 12.14 |
| Type | Data leak |
| Damage | Customer emails and password hashes (number of people undisclosed) |
| Cause | Illegal access, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Hungarian low-cost airline Wizz Air notified of a leak of customer emails and password hashes [Reported].
- It was reported as separate from the airline incidents via APEXX in the same week [Reported].

## 2. Attack Techniques

- The intrusion was detected on December 10; email addresses and password hashes were exposed, and there was no card information. [Reported] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))
- The intrusion method and vulnerability type are undisclosed, and no link to the APEXX incident was mentioned. Where we looked: SecurityWeek. [Reported] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing web/API paths and administrator accounts that reach the member DB.
- **Hash leak:** Review the hash algorithm (salt, iteration count) and force password resets for affected accounts.

## References

- SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12.14): https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
