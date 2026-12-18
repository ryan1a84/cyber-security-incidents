# [Incident Record] Starbucks employee portal Partner Central (USA)

> Summary: 889 accounts taken over via a site impersonating the employee portal, employees' SSNs and account numbers leaked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0310-STARBUCKS |
| Target | Starbucks employee portal Partner Central (USA) |
| Category | Overseas |
| Occurred | 1.19 |
| Disclosed | 3.10 |
| Type | Data leak |
| Damage | 889 employee accounts, SSN and account information leaked |
| Cause | Employee credentials stolen via a site impersonating Partner Central |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On March 10, Starbucks reported an employee data leak to the Maine Attorney General and notified those affected [Official].
- 889 accounts on the employee portal Partner Central were breached; the company said customer data was not affected [Official].

## 2. Attack Techniques

- The attacker obtained employee login information through a website impersonating Partner Central. [Official] ([BleepingComputer, Starbucks discloses data breach affecting hundreds of employees (2026.3)](https://www.bleepingcomputer.com/news/security/starbucks-discloses-data-breach-affecting-hundreds-of-employees/))
- Unauthorized access continued from January 19 to February 11; the company noticed the incident on February 6. [Official] ([BleepingComputer, Starbucks discloses data breach affecting hundreds of employees (2026.3)](https://www.bleepingcomputer.com/news/security/starbucks-discloses-data-breach-affecting-hundreds-of-employees/))
- Leaked items were names, SSNs, dates of birth, financial account numbers and routing numbers. [Official] ([BleepingComputer, Starbucks discloses data breach affecting hundreds of employees (2026.3)](https://www.bleepingcomputer.com/news/security/starbucks-discloses-data-breach-affecting-hundreds-of-employees/))
- The company did not explain why it took 5 days from discovery to blocking access. [Reported] ([BleepingComputer, Starbucks discloses data breach affecting hundreds of employees (2026.3)](https://www.bleepingcomputer.com/news/security/starbucks-discloses-data-breach-affecting-hundreds-of-employees/))

## 3. Prevention Checkpoints

- **Employee portal phishing:** Apply phishing-resistant MFA (FIDO2) to payroll and HR portals so that a password alone cannot log in.
- **Impersonation domain monitoring:** Detect and block domains mimicking the portal name, and raise alerts on logins from new devices and new locations.
- **Damage reduction:** Mask SSNs and account numbers on portal screens.

## References

- BleepingComputer, Starbucks discloses data breach affecting hundreds of employees (2026.3.13): https://www.bleepingcomputer.com/news/security/starbucks-discloses-data-breach-affecting-hundreds-of-employees/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
