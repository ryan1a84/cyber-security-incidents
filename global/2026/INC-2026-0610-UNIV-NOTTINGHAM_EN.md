# [Incident Record] University of Nottingham (UK)

> Summary: Student records system, about 455,000 emails. Reported as a victim of the PeopleSoft zero-day campaign.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0610-UNIV-NOTTINGHAM |
| Target | University of Nottingham (UK) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 6.10 |
| Type | Data leak |
| Damage | Student records system, about 455,000 emails (including passport numbers) |
| Cause | Reported as a victim of the PeopleSoft zero-day campaign |
| Impact Scale | Large |
| Attack Cost | High (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The student records system was breached and data on current students and graduates was posted on the ShinyHunters leak site [Official].
- It was reported alongside other victims of the mass exploitation of the Oracle PeopleSoft zero-day (CVE-2026-35273) in the same period [Reported].
- Even passport numbers, ethnicity and disability information were gathered in a single academic DB [Reported].

## 2. Attack Techniques

- On June 10 the university said a hacker had accessed 'a significant amount of data' in the student records system. [Official] ([SecurityWeek, University of Nottingham confirms breach after hackers leak data (2026.6)](https://www.securityweek.com/university-of-nottingham-confirms-breach-after-hackers-leak-data/))
- ShinyHunters published several GB, reported to contain names, addresses, phone numbers, passport numbers, gender, ethnicity, disability information, nationality and tuition payment history. [Reported] ([SecurityWeek, University of Nottingham confirms breach after hackers leak data (2026.6)](https://www.securityweek.com/university-of-nottingham-confirms-breach-after-hackers-leak-data/))
- HIBP found about 455,000 unique emails in the leaked files. [Reported] ([SecurityWeek, University of Nottingham confirms breach after hackers leak data (2026.6)](https://www.securityweek.com/university-of-nottingham-confirms-breach-after-hackers-leak-data/))
- The University of Nottingham was mentioned in reports on Oracle PeopleSoft zero-day exploitation as an institution that confirmed an incident. [Reported] ([Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6)](https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/))
- ShinyHunters claimed to have leaked data on about 500,000 current and former students. [Claimed] ([Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6)](https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/))
- The university's notice did not disclose the intrusion method. The path is an inference relying on campaign reporting.

## 3. Prevention Checkpoints

- **Academic ERP:** Block external access to management endpoints of the student records system (PeopleSoft, etc.). (based on inferred path)
- **Exfiltration detection:** Alert on bulk queries of the student DB and outbound SSH transfers from servers.
- **Sensitive fields:** Store passport numbers and disability information separately with separate permissions.

## References

- SecurityWeek, University of Nottingham confirms breach after hackers leak data (2026.6.11): https://www.securityweek.com/university-of-nottingham-confirms-breach-after-hackers-leak-data/
- Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6.11): https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
