# [Incident Record] Interlock ransomware exploiting Cisco Secure FMC zero-day CVE-2026-20131 (multiple countries)

> Summary: Interlock ransomware group exploited a zero-day in Cisco's firewall management server from 36 days before disclosure.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0318-CISCO-FMC-INTERLOCK |
| Target | Interlock ransomware exploiting Cisco Secure FMC zero-day CVE-2026-20131 (multiple countries) |
| Category | Overseas |
| Occurred | 1.26 |
| Disclosed | 3.18 |
| Type | Ransomware |
| Damage | Remote root execution on firewall management servers; exploited from 36 days before disclosure |
| Cause | FMC unauthenticated remote code execution zero-day |
| Impact Scale | Small |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On March 18 the Amazon threat intelligence team disclosed the Interlock ransomware group's exploitation of a Cisco Secure Firewall Management Center (FMC) zero-day [Official].
- Cisco disclosed this vulnerability (CVE-2026-20131) on March 4, but exploitation began earlier, on January 26 [Official]. The number of affected organizations was not disclosed.

## 2. Attack Techniques

- CVE-2026-20131 is an FMC vulnerability that allows remote code execution with root privileges without authentication. [Official] ([AWS Security Blog, Amazon threat intelligence teams identify Interlock ransomware campaign targeting enterprise firewalls (2026.3)](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/))
- After Cisco's disclosure, Amazon searched its honeypot (MadPot) records and found exploitation attempts on January 26; a misconfiguration on the attacker's staging server exposed their toolkit. [Official] ([AWS Security Blog, Amazon threat intelligence teams identify Interlock ransomware campaign targeting enterprise firewalls (2026.3)](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/))
- After intrusion, the attackers used PowerShell reconnaissance scripts, JavaScript and Java remote access trojans, a memory-resident Java web shell, and HAProxy relay servers that wipe logs every 5 minutes. [Official] ([AWS Security Blog, Amazon threat intelligence teams identify Interlock ransomware campaign targeting enterprise firewalls (2026.3)](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/))
- ConnectWise ScreenConnect, Volatility and Certify were also used, and an Interlock ransom note and Tor negotiation page were identified. [Official] ([AWS Security Blog, Amazon threat intelligence teams identify Interlock ransomware campaign targeting enterprise firewalls (2026.3)](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/))

## 3. Prevention Checkpoints

- **Security appliance management plane:** Do not expose the FMC management interface to the internet; allow access only from within the management network.
- **Zero-day readiness:** Apply patches as soon as they are released, and hunt back into the pre-disclosure period for traces of web shells, new accounts and remote access tool installations.
- **Log retention:** Send appliance logs in real time to an external collection server so they survive even if the attacker deletes them.

## References

- AWS Security Blog, Amazon threat intelligence teams identify Interlock ransomware campaign targeting enterprise firewalls (2026.3.18): https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
