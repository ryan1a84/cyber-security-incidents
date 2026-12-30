# [Incident Record] PLC attacks on US water utilities (100+ utilities in 12 states, US)

> Summary: About 2,000 controllers locked; some water outages of about two hours; no water quality impact. Exposed Rockwell PLCs reached over internet or cellular; passwords and IPs changed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0730-US-WATER-PLC-CAMPAIGN |
| Target | PLC attacks on US water utilities (100+ utilities in 12 states, US) |
| Category | Overseas |
| Occurred | 7.26 |
| Disclosed | 7.30 |
| Type | OT attack |
| Damage | About 2,000 controllers locked; some water outages of about two hours; no water quality impact |
| Cause | Exposed Rockwell PLCs reached over internet or cellular; passwords and IPs changed |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 7.26 to 7.27: About 2,000 MicroLogix controllers at 100+ water utilities were locked. From 7.28 to 7.31, TURNTAG malware targeted about 300 CompactLogix units. [Reported]
- 7.30: The FBI confirmed incidents in at least seven states. The EPA cites 100+ systems in 12 states. [Reported]
- Alabama: Childersburg Water Works switched to manual operation. [Reported]
- New Jersey: Cape May and Woodbine lost remote monitoring or communications on 7.27. Hamilton Township stopped an attempt found on 8.5. [Reported]
- Michigan: Alpena Township lost monitoring and reprogrammed PLCs; Brown City lost production for about two hours. Algonac was also hit. [Reported]
- South Dakota: Rapid City contained an attempt at a wastewater lift station. [Reported]
- Minnesota (INC-2026-0727-MINNESOTA-WATER-OT) and Georgia (INC-2026-0804-GA-WATER-UTILITIES) have their own records.

## 2. Attack Techniques

- The attackers changed passwords and IPs to lock out operators. In Brown City and Algonac the way in was cellular links. [Reported] ([DysruptionHub, Late July 2026 PLC Attacks (2026.12.17)](https://dysruptionhub.com/incidents/campaigns/late-july-2026-plc-attacks/))
- Some assessments point to Iran, but Dragos names no sponsor. [Reported] ([DysruptionHub, Late July 2026 PLC Attacks (2026.12.17)](https://dysruptionhub.com/incidents/campaigns/late-july-2026-plc-attacks/))
- Where we looked: DysruptionHub campaign assessment, SecurityWeek. Individual utility notices were not read.

## 3. Prevention Checkpoints

- **PLC exposure:** Take PLCs and cellular modems off the internet and put them behind a VPN.
- **Recovery:** Keep offline backups of PLC programs and practice manual operation.

## References

- DysruptionHub, Late July 2026 PLC Attacks (2026.12.17): https://dysruptionhub.com/incidents/campaigns/late-july-2026-plc-attacks/
- SecurityWeek, New Jersey, Alabama Join States Targeted in Water Cyberattacks (2026.8.10): https://www.securityweek.com/new-jersey-alabama-join-states-targeted-in-water-cyberattacks/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
