# [Incident Record] Attorney-General's Department (family dispute resolution register, Australia)

> Summary: Register of about 2,500 practitioners accessed, incl. names, home addresses, birth dates. Flaw in the register system exploited; type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-AU-ATTORNEY-GENERAL |
| Target | Attorney-General's Department (family dispute resolution register, Australia) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.11 |
| Type | Web vulnerability |
| Damage | Register of about 2,500 practitioners accessed, incl. names, home addresses, birth dates |
| Cause | Flaw in the register system exploited; type undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.11: The department confirmed the register was breached. There is no evidence ID documents were taken. [Reported]
- It warned practitioners to consider their physical safety, as home addresses were exposed. They handle family violence cases. [Reported]

## 2. Attack Techniques

- The department found and fixed a flaw but did not name it. [Reported] ([ABC News, Attorney-General's Department hit by cyber attack (2026.12.11)](https://www.abc.net.au/news/2026-12-11/australian-attorney-general-department-hit-by-cyber-attack/107489054))
- Where we looked: ABC News, IronSights.

## 3. Prevention Checkpoints

- **Public registers:** Do not keep home addresses or birth dates behind a public lookup. (based on inferred path)
- **Physical safety:** Phone people whose addresses leaked before emailing them.

## References

- ABC News, Attorney-General's Department hit by cyber attack (2026.12.11): https://www.abc.net.au/news/2026-12-11/australian-attorney-general-department-hit-by-cyber-attack/107489054
- IronSights, Australian Data Breaches 2026 (2026.12.31): https://ironsights.com.au/australian-data-breach-tracker/2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
