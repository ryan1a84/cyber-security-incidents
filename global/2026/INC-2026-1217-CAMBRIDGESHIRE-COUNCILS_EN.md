# [Incident Record] Huntingdonshire, Cambridge City and South Cambridgeshire councils (local government, UK)

> Summary: Planning, housing and benefits work delayed at three councils. One server hit; systems isolated after a Microsoft security alert.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-CAMBRIDGESHIRE-COUNCILS |
| Target | Huntingdonshire, Cambridge City and South Cambridgeshire councils (local government, UK) |
| Category | Overseas |
| Occurred | before 12.10 |
| Disclosed | 12.17 |
| Type | Service outage |
| Damage | Planning, housing and benefits work delayed at three councils |
| Cause | One server hit; systems isolated after a Microsoft security alert |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Huntingdonshire, Cambridge City and South Cambridgeshire councils were hit by a shared cybersecurity incident. They acted on a global Microsoft security alert and advice from the National Cyber Security Centre. [Official]
- Benefits work could not be processed from Dec 10 to 17 and three meetings on Dec 14 to 16 were postponed. As of Dec 24 planning documents and housing applications were still delayed. [Official]
- The council said the incident was limited to a single server that holds no data and that no personal data was breached. [Official]

## 2. Attack Techniques

- One server was affected and no others. [Official] ([Huntingdonshire District Council, Cyber-security incident affecting council services (2026.12)](https://www.huntingdonshire.gov.uk/news/cyber-security-incident-affecting-council-services/))
- The intrusion method and vulnerability type are undisclosed. [Official] ([Huntingdonshire District Council, Cyber-security incident affecting council services (2026.12)](https://www.huntingdonshire.gov.uk/news/cyber-security-incident-affecting-council-services/))
- Where we looked: Huntingdonshire council notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, find servers running products named in Microsoft emergency alerts, patch them and check for signs of compromise.
- **Separate shared IT:** Where several bodies share IT, split networks and accounts so that one server does not stop them all.

## References

- Huntingdonshire District Council, Cyber-security incident affecting council services (2026.12.17): https://www.huntingdonshire.gov.uk/news/cyber-security-incident-affecting-council-services/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
