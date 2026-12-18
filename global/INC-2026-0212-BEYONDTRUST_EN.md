# [Incident Record] Mass exploitation of BeyondTrust remote support RCE CVE-2026-1731 (multiple countries)

> Summary: Intrusions across multiple sectors in 5 countries, ransomware staging footholds. Remote support RCE (CVE-2026-1731) exploited within a day of PoC release.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0212-BEYONDTRUST |
| Target | Mass exploitation of BeyondTrust remote support RCE CVE-2026-1731 (multiple countries) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.12 |
| Type | Vulnerability exploitation |
| Damage | Intrusions across multiple sectors in 5 countries, ransomware staging footholds |
| Cause | Remote support RCE (CVE-2026-1731) exploited within a day of PoC release |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- An unauthenticated remote code execution vulnerability in BeyondTrust Remote Support (RS) and Privileged Remote Access (PRA) was mass-exploited within a day of PoC release [Reported]. The US CISA updated the KEV entry to note that this vulnerability was used in ransomware attacks [Official].

## 2. Attack Techniques

- CVE-2026-1731 (CVSS 9.9) is a vulnerability that lets an unauthenticated attacker execute OS commands through crafted requests; BeyondTrust released a patch in early February. [Official] ([The Hacker News, Researchers Observe In-the-Wild Exploitation of BeyondTrust CVE-2026-1731 (2026.2)](https://thehackernews.com/2026/02/researchers-observe-in-wild.html))
- The PoC was released on February 10 and real-world exploitation began within 24 hours. [Reported] ([SecurityWeek, BeyondTrust Vulnerability Exploited in Ransomware Attacks (2026.2)](https://www.securityweek.com/beyondtrust-vulnerability-exploited-in-ransomware-attacks/amp/))
- watchTowr first observed exploitation; the attacker obtained a company identifier via the get_portal_info endpoint and then opened a WebSocket channel. [Reported] ([The Hacker News, Researchers Observe In-the-Wild Exploitation of BeyondTrust CVE-2026-1731 (2026.2)](https://thehackernews.com/2026/02/researchers-observe-in-wild.html))
- CISA added it to KEV on February 13 and later flagged it as exploited by ransomware. [Official] ([SecurityWeek, BeyondTrust Vulnerability Exploited in Ransomware Attacks (2026.2)](https://www.securityweek.com/beyondtrust-vulnerability-exploited-in-ransomware-attacks/amp/))
- Palo Alto Networks observed reconnaissance, data theft and installation of SparkRAT and VShell at financial, healthcare, education, legal and retail organizations in the US, Canada, Australia, Germany and France. [Reported] ([SecurityWeek, BeyondTrust Vulnerability Exploited in Ransomware Attacks (2026.2)](https://www.securityweek.com/beyondtrust-vulnerability-exploited-in-ransomware-attacks/amp/))

## 3. Prevention Checkpoints

- **Remote support servers:** Patch self-hosted RS and PRA immediately, and reduce internet exposure to what is necessary.
- **Catch it earlier:** Detect new processes, RMM tool installation and web shell creation on remote support servers.
- **Reduce damage:** Reduce privileges of the accounts used by remote support servers and block lateral movement paths into the internal network.

## References

- The Hacker News, Researchers Observe In-the-Wild Exploitation of BeyondTrust CVE-2026-1731 (2026.2): https://thehackernews.com/2026/02/researchers-observe-in-wild.html
- SecurityWeek, BeyondTrust Vulnerability Exploited in Ransomware Attacks (2026.2): https://www.securityweek.com/beyondtrust-vulnerability-exploited-in-ransomware-attacks/amp/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
