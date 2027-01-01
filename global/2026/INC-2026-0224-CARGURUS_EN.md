# [Incident Record] CarGurus (United States)

> Summary: Contact info, addresses, and financing prequalification info of 12.5 million accounts. Unauthorized access, path undisclosed (reported as the work of ShinyHunters).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0224-CARGURUS |
| Target | CarGurus (United States) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.24 |
| Type | Data leak |
| Damage | Contact info, addresses, and financing prequalification info of 12.5 million accounts |
| Cause | Unauthorized access, path undisclosed (reported as the work of ShinyHunters) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Used car marketplace CarGurus confirmed it experienced a cybersecurity incident that has now been contained [Official]. Per Have I Been Pwned, 12.5 million accounts were exposed, and ShinyHunters is named as the group responsible [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The company said the incident was contained and that dealer data feeds, APIs, and core systems were not affected. [Official] ([TechCrunch, CarGurus data breach affects 12.5 million accounts (2026.2)](https://techcrunch.com/2026/02/24/cargurus-data-breach-affects-12-5-million-accounts))
- Leaked items included names, emails, phone numbers, home addresses, financing prequalification application info, and dealer account info. [Reported] ([TechCrunch, CarGurus data breach affects 12.5 million accounts (2026.2)](https://techcrunch.com/2026/02/24/cargurus-data-breach-affects-12-5-million-accounts))
- A 6.1GB archive was published, and analysis found about 70% were addresses exposed for the first time. [Reported] ([SOCRadar, Major Cyber Attacks of February 2026 (2026.3)](https://socradar.io/blog/major-cyber-attacks-february-2026/))
- Where we looked: TechCrunch report (including company statement), SOCRadar February roundup, CM-Alliance February roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** In line with ShinyHunters' tactics in the same period, review help desk account reset procedures and SaaS/SSO account permissions.
- **Reducing damage:** Store sensitive data such as financing prequalification info separately from the general member DB.

## References

- TechCrunch, CarGurus data breach affects 12.5 million accounts (2026.2): https://techcrunch.com/2026/02/24/cargurus-data-breach-affects-12-5-million-accounts
- SOCRadar, Major Cyber Attacks of February 2026 (2026.3): https://socradar.io/blog/major-cyber-attacks-february-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
