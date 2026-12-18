# [Incident Record] Dutch Ministry of Finance (Netherlands)

> Summary: Unauthorized access to a ministry policy department system; some staff work disrupted. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0323-NL-MINFIN |
| Target | Dutch Ministry of Finance (Netherlands) |
| Category | Overseas |
| Occurred | 3.19 |
| Disclosed | 3.23 |
| Type | Compromise |
| Damage | Policy department system compromised; some staff work disrupted |
| Cause | Unauthorized access; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Dutch Ministry of Finance confirmed on March 23 that there had been unauthorized access to a system supporting key work of its policy departments [Official].
- It learned of it on March 19 through third-party notification and blocked access by the 23rd. Tax, customs and benefits systems were not affected [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The number of affected staff and whether data was exfiltrated were also not disclosed. [Reported] ([BleepingComputer, Dutch Ministry of Finance discloses breach affecting employees (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-ministry-of-finance-discloses-breach-affecting-employees/))
- Where we looked: BleepingComputer report on the ministry's announcement. No group claimed responsibility. [Reported] ([BleepingComputer, Dutch Ministry of Finance discloses breach affecting employees (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-ministry-of-finance-discloses-breach-affecting-employees/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** As a case discovered through outside notification, first review external access paths and admin account logs for internal government business systems.
- **Detection:** Connect business system logs to monitoring so anomalous access is caught before outside notification.

## References

- BleepingComputer, Dutch Ministry of Finance discloses breach affecting employees (2026.3.24): https://www.bleepingcomputer.com/news/security/dutch-ministry-of-finance-discloses-breach-affecting-employees/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
