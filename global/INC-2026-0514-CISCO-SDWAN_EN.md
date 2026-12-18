# [Incident Record] Mass exploitation of Cisco Catalyst SD-WAN vulnerabilities (multiple countries)

> Summary: Admin privileges hijacked and web shells installed by chaining an SD-WAN controller authentication bypass with unpatched vulnerabilities.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0514-CISCO-SDWAN |
| Target | Mass exploitation of Cisco Catalyst SD-WAN vulnerabilities (multiple countries) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 5.14 |
| Type | Vulnerability exploitation |
| Damage | Admin privileges on SD-WAN management devices hijacked, web shells installed |
| Cause | Authentication bypass CVE-2026-20182, chained exploitation of unpatched vulnerabilities |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On May 14, Cisco Talos warned that attacks targeting Catalyst SD-WAN controllers and managers were widespread and ongoing [Official]. Exploitation of an authentication bypass by the sophisticated group UAT-8616 appeared together with chained exploitation of unpatched vulnerabilities by multiple groups [Official].

## 2. Attack Techniques

- CVE-2026-20182 is an authentication bypass that grants admin privileges remotely without authentication; it was exploited by UAT-8616 and the scope was said to still be limited. [Official] ([Cisco Talos, Ongoing exploitation of Cisco Catalyst SD-WAN (2026.05.14)](https://blog.talosintelligence.com/sd-wan-ongoing-exploitation/))
- After intrusion, UAT-8616 attempted to add SSH keys, change NETCONF configuration and escalate to root. [Official] ([Cisco Talos, Ongoing exploitation of Cisco Catalyst SD-WAN (2026.05.14)](https://blog.talosintelligence.com/sd-wan-ongoing-exploitation/))
- Chaining CVE-2026-20133, 20128 and 20122, patched in February, allows access to devices without authentication, and unpatched devices were exploited en masse. [Official] ([Cisco Talos, Ongoing exploitation of Cisco Catalyst SD-WAN (2026.05.14)](https://blog.talosintelligence.com/sd-wan-ongoing-exploitation/))
- After intrusion, attackers planted Godzilla and Behinder web shells, Sliver and AdaptixC2, and the XMRig miner, and targeted admin hashes, JWT keys and AWS credentials. [Official] ([Cisco Talos, Ongoing exploitation of Cisco Catalyst SD-WAN (2026.05.14)](https://blog.talosintelligence.com/sd-wan-ongoing-exploitation/))

## 3. Prevention Checkpoints

- **Network management devices:** Take SD-WAN management interfaces off the internet and confirm per device whether the February security updates are applied.
- **Configuration change monitoring:** Receive real-time alerts for SSH key additions and NETCONF changes on management devices.
- **Assume-breach review:** If there was an unpatched period, check for web shells, accounts and JWT keys, and rotate keys.

## References

- Cisco Talos, Ongoing exploitation of Cisco Catalyst SD-WAN (2026.05.14): https://blog.talosintelligence.com/sd-wan-ongoing-exploitation/
- CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06): https://cert.europa.eu/publications/threat-intelligence/cb26-06/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
