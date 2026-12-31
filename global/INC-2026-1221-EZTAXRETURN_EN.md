# [Incident Record] ezTaxReturn (online tax filing, US)

> Summary: About 2.6 million people: names, SSNs, W-2 wage data, tax documents. System compromise; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-EZTAXRETURN |
| Target | ezTaxReturn (online tax filing, US) |
| Category | Overseas |
| Occurred | 12.10 |
| Disclosed | 12.21 |
| Type | Data leak |
| Damage | About 2.6 million people: names, SSNs, W-2 wage data, tax documents |
| Cause | System compromise; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.10: The breach occurred and was found the same day. Customers were told on 12.21. [Reported]
- Wisconsin and Oregon authorities list about 2.6 million people. [Reported]
- The IRS identity protection PIN system is offline until mid-January, which makes false refund claims harder to stop. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. No public company statement was found. [Reported] ([SecurityWeek, ezTaxReturn Data Breach Impacts 2.6 Million People (2026.12.30)](https://www.securityweek.com/eztaxreturn-data-breach-impacts-2-6-million-people/))
- Where we looked: SecurityWeek, ForeThreat.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Move past returns off the online DB and encrypt them separately.
- **Retention:** Delete tax documents once the legal retention period ends.

## References

- SecurityWeek, ezTaxReturn Data Breach Impacts 2.6 Million People (2026.12.30): https://www.securityweek.com/eztaxreturn-data-breach-impacts-2-6-million-people/
- ForeThreat, ezTaxReturn data breach (2026.12.30): https://forethreat.com/news/eztaxreturn-data-breach-2-6-million-customers-tax-information-dec-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
