# [Incident Record] Australia Post (postal service, Australia)

> Summary: Personal data of about 5 million customers and 335,000 employees. Unauthorized access to customer and employee data; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1208-AUSTRALIA-POST |
| Target | Australia Post (postal service, Australia) |
| Category | Overseas |
| Occurred | 12.4 (detected) |
| Disclosed | 12.8 |
| Type | Data leak |
| Damage | Personal data of about 5 million customers and 335,000 employees |
| Cause | Unauthorized access to customer and employee data; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- It became aware of the incident on Friday, December 4, and disclosed it on December 8. About 5 million customers and 335,000 current and former employees, about 5.3 million in total, are affected [Official].
- For customers, names, addresses and emails were taken; for employees, also phone numbers, dates of birth, salaries and superannuation fund names. It said there were no card, bank account, tax file, passport or driver's license numbers [Official].
- Although it was the year-end parcel peak season, it said mail and parcel operations were not affected and the incident was contained [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([SecurityWeek, Australia Post Data Breach Impacts 5.3 Million People (2026.12.9)](https://www.securityweek.com/australia-post-data-breach-impacts-5-3-million-people/amp/))
- It said only "unauthorized access to customer and employee data" and did not even disclose which system. [Reported] ([Cyber Daily, Australia Post discloses cyber attack, employee and customer data compromised (2026.12.9)](https://www.cyberdaily.au/security/14551-australia-post-discloses-cyber-attack-employee-customer-data-compromised))
- Where we looked: SecurityWeek and Cyber Daily reports covering Australia Post's announcement.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review external access paths and admin accounts of systems holding both customer and employee data.
- **HR data:** Clean up HR data past its retention period, such as salary and pension information of former employees.

## References

- SecurityWeek, Australia Post Data Breach Impacts 5.3 Million People (2026.12.9): https://www.securityweek.com/australia-post-data-breach-impacts-5-3-million-people/amp/
- Cyber Daily, Australia Post discloses cyber attack, employee and customer data compromised (2026.12.9): https://www.cyberdaily.au/security/14551-australia-post-discloses-cyber-attack-employee-customer-data-compromised

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
