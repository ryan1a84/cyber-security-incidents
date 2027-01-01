# [Incident Record] Warlock ransomware SharePoint exploitation (multiple Portuguese- and Spanish-speaking countries)

> Summary: Warlock ransomware targeting water utilities, telecoms, local governments and universities. Likely entered through SharePoint vulnerabilities, disabled EDR, then deployed via GPO.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1002-WARLOCK-SHAREPOINT |
| Target | Warlock ransomware SharePoint exploitation (multiple Portuguese- and Spanish-speaking countries) |
| Category | Overseas |
| Occurred | 7.22 |
| Disclosed | 10.1 |
| Type | Ransomware |
| Damage | Intrusions into water utilities, telecoms, local governments and universities; ransomware on 33+ machines |
| Cause | Likely exploitation of on-premises SharePoint vulnerabilities (CVE not specified), web shell installed |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Symantec and Carbon Black disclosed recent intrusions by the group that develops Warlock ransomware (Longlegs). The victims are a water utility, telecom operators, local government agencies and universities [Reported].
- Activity in the last two months was concentrated in Portuguese- and Spanish-speaking countries in Europe, Africa and Latin America, and the victim organizations were not named [Reported].
- In one intrusion, after initial access on July 22, ransomware was executed on at least 33 machines on July 31 [Reported].

## 2. Attack Techniques

- Symantec assessed that initial access was likely exploitation of on-premises SharePoint vulnerabilities and did not specify which. Warlock became known for exploiting the ToolShell chain in 2025 (CVE-2025-49704, 49706, 53770, 53771). A web shell was planted after entry. [Reported] ([Symantec·Carbon Black, Warlock ransomware critical infrastructure (2026.10.1)](https://www.security.com/threat-intelligence/warlock-ransomware-critical-infrastructure))
- Within about 2 hours they ran an EDR killer that turned off security products on 40+ machines, and in some attacks used BYOVD with a vulnerable signed driver (K7RKScan, CVE-2025-1055). [Reported] ([BleepingComputer, Warlock ransomware breach SharePoint in water, telecom operator attacks (2026.10.2)](https://www.bleepingcomputer.com/news/security/warlock-ransomware-breach-sharepoint-in-water-telecom-operator-attacks/))
- They used NetExec for AD reconnaissance, password spraying and remote command execution, and installed VS Code Insiders as a service to maintain remote access via its tunnel feature. [Reported] ([BleepingComputer, Warlock ransomware breach SharePoint in water, telecom operator attacks (2026.10.2)](https://www.bleepingcomputer.com/news/security/warlock-ransomware-breach-sharepoint-in-water-telecom-operator-attacks/))
- They put the ransomware on the domain SYSVOL share and spread it via logon scripts and Group Policy (GPO). [Reported] ([BleepingComputer, Warlock ransomware breach SharePoint in water, telecom operator attacks (2026.10.2)](https://www.bleepingcomputer.com/news/security/warlock-ransomware-breach-sharepoint-in-water-telecom-operator-attacks/))

## 3. Prevention Checkpoints

- **SharePoint:** Check whether security updates (including ToolShell) are applied to on-premises SharePoint, look for web shell traces, and reduce external exposure. (based on inferred path)
- **EDR tampering:** Turn on the vulnerable driver blocklist and EDR tamper protection, and raise an alert when security agents turn off on multiple endpoints at once.
- **Deployment path:** Add SYSVOL and GPO changes and execution of remote tunnels such as VS Code tunnels to detection rules.

## References

- BleepingComputer, Warlock ransomware breach SharePoint in water, telecom operator attacks (2026.10.2): https://www.bleepingcomputer.com/news/security/warlock-ransomware-breach-sharepoint-in-water-telecom-operator-attacks/
- Symantec·Carbon Black, Warlock ransomware critical infrastructure (2026.10.1): https://www.security.com/threat-intelligence/warlock-ransomware-critical-infrastructure

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
