# [Incident Record] Mass exploitation of Oracle PeopleSoft zero-day (CVE-2026-35273) (USA and others)

> Summary: Over 100 organizations notified, 68% universities. ShinyHunters exploited an unauthenticated RCE zero-day.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0610-ORACLE-PEOPLESOFT |
| Target | Mass exploitation of Oracle PeopleSoft zero-day (CVE-2026-35273) (USA and others) |
| Category | Overseas |
| Occurred | 5.27 |
| Disclosed | 6.10 |
| Type | Data leak |
| Damage | Over 100 organizations notified, 68% universities |
| Cause | Exploitation of unauthenticated RCE zero-day in PeopleSoft EMHub |
| Impact Scale | Large |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- ShinyHunters targeted about 100 organizations, mostly universities, with an unauthenticated remote code execution zero-day in Oracle PeopleSoft [Official].
- Oracle issued an out-of-band security alert on June 10. The University of Nottingham in the UK and others were reported as victims [Reported].
- The common cause was that admin functions of academic/HR ERP were open to the internet. This compares directly with incidents involving academic systems at Korean universities [Inferred].

## 2. Attack Techniques

- On June 10 Oracle issued a security alert for CVE-2026-35273, an unauthenticated remote code execution vulnerability in PeopleTools 8.61 and 8.62. [Official] ([Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6)](https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/))
- GTIG/Mandiant said ShinyHunters (UNC6240) targeted the Environment Management Hub (PSEMHUB) from May 27 to June 9, before the alert, and judged it a zero-day. [Official] ([Google Cloud Threat Intelligence (GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- The targeted endpoints were /PSEMHUB/* and /PSIGW/HttpListeningConnector, and a JSP web shell was planted inside PSEMHUB.war. [Official] ([Google Cloud Threat Intelligence (GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- The attackers may have induced outbound SMB (445) connections to capture the NetNTLM hash of the server machine account. [Official] ([Google Cloud Threat Intelligence (GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- They maintained remote control with a MeshCentral agent disguised as an Azure service, spread internally by guessing SSH credentials, then compressed data with zstd and exfiltrated it over SSH. [Official] ([Google Cloud Threat Intelligence (GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- GTIG notified over 100 organizations associated with vulnerable endpoints; the US had the most, and 68% are higher education institutions. [Official] ([Google Cloud Threat Intelligence (GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- ShinyHunters claimed it used a gadget chain combining old vulnerabilities and the zero-day and stole data from over 100 organizations. [Claimed] ([Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6)](https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/))

## 3. Prevention Checkpoints

- **PeopleSoft EMHub:** Take down unused PSEMHUB, and if that is not possible, block external access to /PSEMHUB/* and /PSIGW/HttpListeningConnector at the perimeter.
- **Log review:** Look for external POSTs to /PSEMHUB/hub, requests containing internal IPs (SSRF), and outbound 445 connections from PeopleSoft servers.
- **Server credentials:** Rotate accounts and SSH keys in configuration files (psappsrv.cfg, etc.) immediately upon confirming an incident.

## References

- Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6.11): https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/
- Google Cloud Threat Intelligence (GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6.11): https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
