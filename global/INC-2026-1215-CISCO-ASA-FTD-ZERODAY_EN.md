# [Incident Record] Cisco Secure Firewall ASA/FTD zero-day CVE-2026-131524 (multiple countries)

> Summary: Root access to VPN firewalls, victim count undisclosed. Unauthenticated RCE in the VPN web server (CVSS 10.0).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-CISCO-ASA-FTD-ZERODAY |
| Target | Cisco Secure Firewall ASA/FTD zero-day CVE-2026-131524 (multiple countries) |
| Category | Overseas |
| Occurred | Exploitation known since 2026.11 |
| Disclosed | 12.16 |
| Type | Mass vulnerability exploitation |
| Damage | Root access to VPN firewalls, victim count undisclosed |
| Cause | Unauthenticated RCE in the VPN web server (CVSS 10.0) |
| Impact Scale | Large |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- On December 16 Cisco disclosed that CVE-2026-131524 (CVSS 10.0) in the VPN web server of ASA and FTD firewalls was exploited in the wild. It became aware of exploitation in November. [Official]
- Devices with remote-access VPN enabled are exposed; 133 ASA and 60 FTD releases are affected. Attackers and victim numbers were not disclosed. [Reported]
- The fix had shipped in the September 16 hardening releases without a separate CVE. CISA added it to KEV and called for forensic triage. [Reported]

## 2. Attack Techniques

- With SSL VPN or IKEv2 remote access with client services enabled, an unauthenticated attacker can run code as root or crash the device. [Reported] ([The Hacker News, Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls (2026.12)](https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html))
- There is no workaround, and updating does not remove an intrusion that already happened. [Reported] ([The Hacker News, Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls (2026.12)](https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html))
- Where we looked: Cisco advisory, The Hacker News.

## 3. Prevention Checkpoints

- **Treat hardening releases as patches:** Apply hardening releases to internet-facing VPN devices promptly even when no CVE is attached.
- **Check devices for compromise:** For devices exposed unpatched since November, review configuration, accounts and memory, then rotate credentials.

## References

- The Hacker News, Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls (2026.12.16): https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html
- Cisco, cisco-sa-asaftd-vpn-rce-r4rHZ4QV (2026.12.16): https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
