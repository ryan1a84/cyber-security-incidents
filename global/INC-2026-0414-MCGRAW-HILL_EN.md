# [Incident Record] McGraw-Hill (US)

> Summary: Names and contact details of about 13.5 million accounts leaked. Misconfiguration of a public Salesforce web page.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0414-MCGRAW-HILL |
| Target | McGraw-Hill (US) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.14 |
| Type | Data leak |
| Damage | Names and contact details of about 13.5 million accounts leaked |
| Cause | Misconfiguration of a Salesforce-hosted web page |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Educational publisher McGraw-Hill confirmed that data was taken due to a misconfiguration of a web page it hosted on Salesforce [Official]. The company called it 'limited, non-sensitive' information, but the leaked data was counted at about 13.5 million accounts [Reported].

## 2. Attack Techniques

- It said there was unauthorized access to limited data on a Salesforce-hosted web page of its platform, and that this was part of Salesforce misconfigurations spanning multiple organizations. [Official] ([BleepingComputer, McGraw-Hill confirms data breach following extortion threat (2026.4.14)](https://www.bleepingcomputer.com/news/security/mcgraw-hill-confirms-data-breach-following-extortion-threat/))
- It said its Salesforce account, customer DB, course materials and internal systems were not involved, and there were no SSNs, financial accounts or student data. [Official] ([BleepingComputer, McGraw-Hill confirms data breach following extortion threat (2026.4.14)](https://www.bleepingcomputer.com/news/security/mcgraw-hill-confirms-data-breach-following-extortion-threat/))
- The leaked data was counted as names, emails, phone numbers and addresses of about 13.5 million accounts. [Reported] ([Check Point Research, 20th April – Threat Intelligence Report (2026.4.20)](https://research.checkpoint.com/2026/20th-april-threat-intelligence-report/))
- ShinyHunters claimed to hold 45 million records and announced it would publish them on April 14. [Claimed] ([BleepingComputer, McGraw-Hill confirms data breach following extortion threat (2026.4.14)](https://www.bleepingcomputer.com/news/security/mcgraw-hill-confirms-data-breach-following-extortion-threat/))

## 3. Prevention Checkpoints

- **Public web pages:** Review guest user permissions and object sharing settings on public Salesforce sites to block unauthenticated lookups. (based on inferred path)
- **SaaS configuration assessment:** Regularly assess SaaS security settings and detect bulk lookups going out through public pages.

## References

- BleepingComputer, McGraw-Hill confirms data breach following extortion threat (2026.4.14): https://www.bleepingcomputer.com/news/security/mcgraw-hill-confirms-data-breach-following-extortion-threat/
- Check Point Research, 20th April – Threat Intelligence Report (2026.4.20): https://research.checkpoint.com/2026/20th-april-threat-intelligence-report/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
