# [Incident Record] San Diego Superior Court (California, USA)

> Summary: Some court online services down, hearings unaffected. NemesIIS flaw in Microsoft web servers exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-SAN-DIEGO-SUPERIOR-COURT |
| Target | San Diego Superior Court (California, USA) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.14 |
| Type | Service outage |
| Damage | Some court online services down, hearings unaffected |
| Cause | NemesIIS flaw in Microsoft web servers exploited |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- San Diego Superior Court in California said in a December 14 notice that a cyber incident disrupted some of its online services. [Reported]
- IT staff stopped the activity and restored several servers. Court calendars were unaffected, and no compromise of sensitive data has been confirmed. [Reported]

## 2. Attack Techniques

- The court attributed the incident to the NemesIIS vulnerability in Microsoft web servers. [Reported] ([DysruptionHub, Cyber incident disrupts San Diego Superior Court's online services (2026.12)](https://dysruptionhub.com/san-diego-superior-court-california-online-services-cyber-incident/))
- Where we looked: DysruptionHub.

## 3. Prevention Checkpoints

- **Patch NemesIIS:** Find and patch all internet-facing IIS servers and check for webshells and odd processes from before the patch.
- **Separate public services:** Keep public web services such as lookups and payments on a different network from calendars and case management.

## References

- DysruptionHub, Cyber incident disrupts San Diego Superior Court's online services (2026.12.15): https://dysruptionhub.com/san-diego-superior-court-california-online-services-cyber-incident/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
