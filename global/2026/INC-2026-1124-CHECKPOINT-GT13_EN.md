# [Incident Record] Check Point management server takeover GT13 (17 countries)

> Summary: 24 management servers, 22 organizations in 17 countries. Exploitation of a management server authentication bypass (CVE-2026-16232) disclosed in July.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-CHECKPOINT-GT13 |
| Target | Check Point management server takeover GT13 (17 countries) |
| Category | Overseas |
| Occurred | 10.17–11.2 (observation period) |
| Disclosed | 11.24 |
| Type | Compromise campaign |
| Damage | 24 management servers, 22 organizations in 17 countries |
| Cause | Exploitation of a management server authentication bypass (CVE-2026-16232) disclosed in July |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- GreyNoise observed attacks it calls GT13 from October 17 to November 2, reported on November 24 [Reported].
- 24 Check Point management servers at 22 organizations in 17 countries, in government, finance, energy, transport, mining, manufacturing and other sectors, were taken over [Reported].

## 2. Attack Techniques

- The attackers used the SmartConsole authentication bypass (CVE-2026-16232) that Check Point flagged as exploited in July, using a modified public Metasploit module. [Official] ([BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24)](https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations))
- They stole firewall DBs, credentials, configurations and internal CA files, and in some cases unloaded security policies to disable firewall protection. [Reported] ([BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24)](https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations))
- Attacks came from 99 IPs, including compromised Check Point devices and ExpressVPN exit nodes. [Reported] ([BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24)](https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations))
- GreyNoise suspected the use of AI attack tools, but this was not confirmed. [Inferred] ([BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24)](https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations))
- The article does not state whether this vulnerability was the initial access or whether the affected servers were unpatched. [Reported] ([BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24)](https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations))

## 3. Prevention Checkpoints

- **Management server patching:** Apply the CVE-2026-16232 patch and protections, and block management ports from outside. (based on inferred path)
- **Monitoring admin actions:** Alert immediately on admin operations such as policy unloads and new certificate issuance.
- **Credential rotation:** If a management server is suspected, rotate all firewall and CA credentials.

## References

- BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24): https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
