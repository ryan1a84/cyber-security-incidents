# [Incident Record] City of Sault Ste. Marie (Ontario, Canada)

> Summary: Online property tax offline; personal data in old logs stolen. Microsoft web server flaw exploited, log files encrypted.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-SAULT-STE-MARIE |
| Target | City of Sault Ste. Marie (Ontario, Canada) |
| Category | Overseas |
| Occurred | 12.21 detected |
| Disclosed | 12.22 |
| Type | Ransomware |
| Damage | Online property tax offline; personal data in old logs stolen |
| Cause | Microsoft web server flaw exploited, log files encrypted |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Sault Ste. Marie, Ontario, learned on December 21 that the server for its Virtual City Hall service was hit by ransomware and took online property tax payments offline the next day. [Reported]
- Personal data of some users left in web server logs from 2019, 2021, 2022 and 2024 was taken. The number of people is still being determined. [Reported]
- The server sat outside the city's core network, so other services kept running. [Reported]

## 2. Attack Techniques

- An outsider exploited a flaw in the Microsoft web server hosting the service, copied and encrypted log files and left a ransom note. The CVE was not disclosed. [Reported] ([BNN Bloomberg, Ransomware attack forces City of Sault Ste. Marie to take online property tax service offline (2026.12)](https://www.bnnbloomberg.ca/business/technology/2026/12/23/ransomware-attack-forces-city-of-sault-ste-marie-to-take-online-property-tax-service-offline/))
- Where we looked: BNN Bloomberg.

## 3. Prevention Checkpoints

- **Keep personal data out of logs:** Turn off verbose logging after testing or upgrades and delete logs that contain personal data right away.
- **Patch web servers:** Apply critical patches to public service web servers within a day.

## References

- BNN Bloomberg, Ransomware attack forces City of Sault Ste. Marie to take online property tax service offline (2026.12.22): https://www.bnnbloomberg.ca/business/technology/2026/12/23/ransomware-attack-forces-city-of-sault-ste-marie-to-take-online-property-tax-service-offline/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
