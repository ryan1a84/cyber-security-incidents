# [Incident Record] The Hospital for Sick Children, SickKids (토론토 아동병원) (Canada)

> Summary: Employee and job applicant data exposed through a third-party software vulnerability. Clinical systems and patient data unaffected.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0821-SICKKIDS |
| Target | The Hospital for Sick Children, SickKids (Canada) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 8.21 |
| Type | Data leak |
| Damage | Possible exposure of personal data of current and former employees and applicants |
| Cause | Third-party software vulnerability; product undisclosed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Hospital for Sick Children (SickKids) in Toronto announced in the third week of August that employee and job applicant personal data may have been exposed [Official].
- Those affected are current and former employees and applicants of SickKids, the pediatric clinic Boomerang and the SickKids Foundation; 24 months of credit monitoring is offered [Official].

## 2. Attack Techniques

- The hospital said the cause was a vulnerability in third-party software also used by other organizations, but did not name the product or CVE. [Official] ([BleepingComputer, SickKids employee and applicant data exposed (2026.8)](https://www.bleepingcomputer.com/news/security/sickkids-data-breach-exposes-employee-and-job-applicant-info/))
- The external careers site was taken down briefly and then restored. [Official] ([BleepingComputer, SickKids employee and applicant data exposed (2026.8)](https://www.bleepingcomputer.com/news/security/sickkids-data-breach-exposes-employee-and-job-applicant-info/))
- It said clinical systems and patient data were not affected. [Official] ([BleepingComputer, SickKids employee and applicant data exposed (2026.8)](https://www.bleepingcomputer.com/news/security/sickkids-data-breach-exposes-employee-and-job-applicant-info/))

## 3. Prevention Checkpoints

- **Recruiting systems:** Subscribe to security advisories for external recruiting and HR software that collects applicant data, and apply patches immediately. (based on inferred path)
- **Reducing damage:** Separate the careers site from the HR DB, and delete past applicant data after the retention period.

## References

- BleepingComputer, SickKids data breach exposes employee and job applicant info (2026.8.21): https://www.bleepingcomputer.com/news/security/sickkids-data-breach-exposes-employee-and-job-applicant-info/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
