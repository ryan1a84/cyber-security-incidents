# [Incident Record] Singapore's Four Telcos Singtel, StarHub, M1, SIMBA (Singapore)

> Summary: Internal networks of four telcos penetrated, network technical data leaked. Perimeter bypassed via a firewall zero-day, then hidden with rootkits.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0209-SG-TELCOS-UNC3886 |
| Target | Singapore's four telcos Singtel, StarHub, M1, SIMBA (Singapore) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.9 |
| Type | State-sponsored intrusion |
| Damage | Internal networks of four telcos penetrated, network technical data leaked |
| Cause | Perimeter bypassed via a firewall zero-day, then hidden with rootkits |
| Impact Scale | Medium |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Singapore government disclosed that China-linked APT group UNC3886 had targeted all four major telcos [Official]. It was the largest-ever joint operation, with more than 100 defenders responding for over 11 months, and the government said there was no customer data leak or service outage [Official].

## 2. Attack Techniques

- The attacker bypassed the telcos' perimeter firewalls using a zero-day vulnerability. [Official] ([Cyber Security Agency of Singapore (CSA), Largest Multi-Agency Cyber Operation Mounted to Counter Threat Posed by APT Actor UNC3886 (2026.2)](https://csa.gov.sg/news-events/press-releases/largest-multi-agency-cyber-operation-mounted-to-counter-threat-posed-by-advanced-persistent-threat--apt--actor-unc3886-to-singapore-s-telecommunications-sector))
- Rootkits were used to maintain access and hide activity, forcing defenders to inspect the entire network. [Official] ([Cyber Security Agency of Singapore (CSA), Largest Multi-Agency Cyber Operation Mounted to Counter Threat Posed by APT Actor UNC3886 (2026.2)](https://csa.gov.sg/news-events/press-releases/largest-multi-agency-cyber-operation-mounted-to-counter-threat-posed-by-advanced-persistent-threat--apt--actor-unc3886-to-singapore-s-telecommunications-sector))
- The attacker accessed some networks and systems, reached core systems to a limited extent, and exfiltrated a small amount of mainly network-related technical data. [Official] ([Cyber Security Agency of Singapore (CSA), Largest Multi-Agency Cyber Operation Mounted to Counter Threat Posed by APT Actor UNC3886 (2026.2)](https://csa.gov.sg/news-events/press-releases/largest-multi-agency-cyber-operation-mounted-to-counter-threat-posed-by-advanced-persistent-threat--apt--actor-unc3886-to-singapore-s-telecommunications-sector))
- The firewall vendor and product name and the rootkit name were not disclosed. [Reported] ([Help Net Security, Singapore telcos breached in China-linked cyber espionage campaign (2026.2)](https://www.helpnetsecurity.com/2026/02/10/singapore-telecommunications-unc3886-cyber-espionage/))

## 3. Prevention Checkpoints

- **Perimeter devices:** Block management interfaces of perimeter devices such as firewalls and VPNs from outside, and apply vendor emergency advisories immediately.
- **Detecting concealment:** Do not rely only on the device's own logs; find rootkits through integrity checks and external traffic analysis.
- **Reducing damage:** Separate the management network for core telecom systems and keep them unreachable directly from perimeter devices.

## References

- Cyber Security Agency of Singapore (CSA), Largest Multi-Agency Cyber Operation Mounted to Counter Threat Posed by APT Actor UNC3886 (2026.2): https://csa.gov.sg/news-events/press-releases/largest-multi-agency-cyber-operation-mounted-to-counter-threat-posed-by-advanced-persistent-threat--apt--actor-unc3886-to-singapore-s-telecommunications-sector
- Help Net Security, Singapore telcos breached in China-linked cyber espionage campaign (2026.2): https://www.helpnetsecurity.com/2026/02/10/singapore-telecommunications-unc3886-cyber-espionage/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
