# [Incident Record] Navia Benefit Solutions (US)

> Summary: SSNs of about 2.7 million people leaked from a benefits outsourced processor. Other people's records looked up just by changing API request values (BOLA).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0319-NAVIA |
| Target | Navia Benefit Solutions (US) |
| Category | Overseas |
| Occurred | 2025.12.22 |
| Disclosed | 3.19 |
| Type | Data leak |
| Damage | SSNs, dates of birth and benefits enrollment information of about 2.7 million people |
| Cause | Exploitation of an API object-level authorization flaw (BOLA) |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Navia, which administers benefits (HRA, FSA, COBRA) for over 10,000 employers, announced a data leak affecting about 2.7 million people [Official].
- Unauthorized access continued from December 22, 2025 to January 15, 2026, and anomalies were noticed on January 23 [Official].
- Client company HackerOne also separately reported that 287 employees were affected. The disclosure date is based on the first report (3.19); the company's notice date could not be confirmed [Inferred].

## 2. Attack Techniques

- An unidentified attacker viewed and exfiltrated information during the above period; items were name, date of birth, SSN, contact details and HRA/FSA/COBRA enrollment information. [Official] ([BleepingComputer, Navia discloses data breach impacting 2.7 million people (2026.3)](https://www.bleepingcomputer.com/news/security/navia-discloses-data-breach-impacting-27-million-people/))
- Client company HackerOne said in its filing with the Maine Attorney General that Navia data was accessed because of an object-level authorization flaw (BOLA). [Official] ([BleepingComputer, HackerOne discloses employee data breach after Navia hack (2026.3)](https://www.bleepingcomputer.com/news/security/hackerone-discloses-employee-data-breach-after-navia-hack/))
- It appears that changing a request parameter (identifier) returned other users' records. [Inferred] ([BleepingComputer, HackerOne discloses employee data breach after Navia hack (2026.3)](https://www.bleepingcomputer.com/news/security/hackerone-discloses-employee-data-breach-after-navia-hack/))

## 3. Prevention Checkpoints

- **API authorization checks:** In every lookup API, verify on the server that the requested object belongs to the logged-in user.
- **Abnormal lookup detection:** Block and alert when one account looks up other identifiers sequentially or in bulk.
- **Outsourced processor review:** Make API security assessment results a contract condition for benefits and payroll outsourced processors entrusted with personal data.

## References

- BleepingComputer, Navia discloses data breach impacting 2.7 million people (2026.3.19): https://www.bleepingcomputer.com/news/security/navia-discloses-data-breach-impacting-27-million-people/
- BleepingComputer, HackerOne discloses employee data breach after Navia hack (2026.3.24): https://www.bleepingcomputer.com/news/security/hackerone-discloses-employee-data-breach-after-navia-hack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
