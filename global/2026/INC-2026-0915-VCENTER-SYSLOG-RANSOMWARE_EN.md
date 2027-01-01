# [Incident Record] Ransomware exploitation of VMware vCenter Syslog RCE (47 countries)

> Summary: CISA warned that even ransomware groups are exploiting the unauthenticated vCenter RCE (CVE-2026-59310) patched in late July. Compromise of 361 IPs in 47 countries confirmed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0915-VCENTER-SYSLOG-RANSOMWARE |
| Target | Ransomware exploitation of VMware vCenter Syslog RCE (47 countries) |
| Category | Overseas |
| Occurred | From mid-August |
| Disclosed | 9.15 |
| Type | Mass vulnerability exploitation |
| Damage | Compromise of 361 IPs in 47 countries confirmed, exploited by ransomware groups |
| Cause | Attacks on unpatched servers via vCenter Syslog path traversal RCE (CVE-2026-59310) |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On July 29 Broadcom fixed CVE-2026-59310, a path manipulation (directory traversal) vulnerability in the vCenter Syslog server, and recommended urgent application. It allows unauthenticated remote code execution [Reported].
- Exploitation by an APT was reported in mid-August, and in September CISA revised the KEV entry to say ransomware groups were also exploiting it [Official]. Compromise of 361 IPs in 47 countries was counted [Reported].

## 2. Attack Techniques

- Arbitrary code is executed without authentication through the path manipulation vulnerability in the Syslog server. [Reported] ([BleepingComputer, CISA: Critical VMware vCenter RCE flaw now exploited by ransomware gangs (2026.9)](https://bleepingcomputer.com/news/security/cisa-critical-vmware-vcenter-rce-flaw-now-exploited-by-ransomware-gangs))
- About two weeks after the patch, security firm QUIRSO reported exploitation by a suspected APT, and the attackers secured persistent access with a reverse SSH tool. [Reported] ([BleepingComputer, CISA: Critical VMware vCenter RCE flaw now exploited by ransomware gangs (2026.9)](https://bleepingcomputer.com/news/security/cisa-critical-vmware-vcenter-rce-flaw-now-exploited-by-ransomware-gangs))
- CISA added it to KEV and told federal agencies to act within 3 days, then over a weekend updated the entry to ransomware exploitation. [Official] ([BleepingComputer, CISA: Critical VMware vCenter RCE flaw now exploited by ransomware gangs (2026.9)](https://bleepingcomputer.com/news/security/cisa-critical-vmware-vcenter-rce-flaw-now-exploited-by-ransomware-gangs))
- According to Shadowserver, more than 450 vCenter instances are exposed to the internet. The ransomware group names were not disclosed. [Reported] ([BleepingComputer, CISA: Critical VMware vCenter RCE flaw now exploited by ransomware gangs (2026.9)](https://bleepingcomputer.com/news/security/cisa-critical-vmware-vcenter-rce-flaw-now-exploited-by-ransomware-gangs))

## 3. Prevention Checkpoints

- **vCenter patching:** Apply the CVE-2026-59310 patch and detach vCenter management and Syslog ports from the internet and user networks.
- **Catch it earlier:** Detect new SSH tunnels, external connections and unfamiliar processes on the vCenter appliance.
- **Reduce damage:** Keep ESXi and vCenter backups in immutable storage separated from the management network, and run recovery drills for bulk encryption of virtual machines.

## References

- BleepingComputer, CISA: Critical VMware vCenter RCE flaw now exploited by ransomware gangs (2026.9.15): https://bleepingcomputer.com/news/security/cisa-critical-vmware-vcenter-rce-flaw-now-exploited-by-ransomware-gangs
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
