# [Incident Record] Nissan North America (PeopleSoft payroll system, USA)

> Summary: Payroll, account and Social Security numbers of employees in 4 countries including North America. Victim of a campaign exploiting an undisclosed Oracle PeopleSoft vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0630-NISSAN-NA-PEOPLESOFT |
| Target | Nissan North America (PeopleSoft payroll system, USA) |
| Category | Overseas |
| Occurred | 5.27 |
| Disclosed | 6.30 |
| Type | Data leak |
| Damage | Account and Social Security numbers of employees in the US, Canada, Mexico and Brazil |
| Cause | Exploitation of an undisclosed Oracle PeopleSoft vulnerability; targeted attack |
| Impact Scale | Large |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Nissan North America's system was breached between May 27 and June 9, and data of current and former employees was leaked [Reported].
- Oracle notified Nissan first, and Nissan said it had been targeted [Reported].
- It appears to be one of the victims of the campaign in the same period in which ShinyHunters hit about 100 organizations with a PeopleSoft zero-day (INC-2026-0610-ORACLE-PEOPLESOFT) [Inferred].

## 2. Attack Techniques

- Nissan told employees that it "was notified of a cyber incident by Oracle and confirmed that Nissan was a target of this attack". [Reported] ([Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6)](https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/))
- Nissan described the cause only as an "unknown vulnerability" in PeopleSoft. [Reported] ([Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6)](https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/))
- Items possibly leaked: contact details, bank accounts, Social Security numbers or equivalent national identifiers, financial and tax records, and dependent and beneficiary information. [Reported] ([Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6)](https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/))
- After the incident, payroll lookups and payroll account changes were restricted to the internal network or VPN. [Reported] ([Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6)](https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/))
- The intrusion period (5.27–6.9) overlaps with the ShinyHunters campaign timing disclosed by Mandiant, so it appears to be the same zero-day (CVE-2026-35273). The article does not give a CVE number. [Inferred] ([Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6)](https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/))

## 3. Prevention Checkpoints

- **Internet-exposed ERP/HR:** Move HR and payroll systems such as PeopleSoft behind the internal network/VPN so they are not directly reachable from outside.
- **Payroll account changes:** Allow account changes only from the internal network with additional authentication, and send change notifications to the employee.
- **Responding to vendor notices:** For a zero-day reported by a vendor, review access logs backward to check for compromise even before patching.

## References

- Cybernews, Nissan Oracle PeopleSoft employee data breach (2026.6.30): https://cybernews.com/security/nissan-oracle-peoplesoft-employee-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
