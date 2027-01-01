# [Incident Record] Polish Renewable Energy Plants and Combined Heat and Power Plant (Poland)

> Summary: Wiper attack on 30-plus wind and solar sites and a CHP plant. Via vulnerable FortiGate.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0124-POLAND-ENERGY |
| Target | Polish renewable energy plants and combined heat and power plant (Poland) |
| Category | Overseas |
| Occurred | 2025.12.29 |
| Disclosed | 1.24 |
| Type | Destructive attack (wiper) |
| Damage | Loss of remote control at 30-plus renewable sites, RTU firmware damaged |
| Cause | Via vulnerable FortiGate; accounts without 2FA and default passwords |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On December 29, 2025, 30-plus wind and solar plants in Poland, a combined heat and power plant supplying heat to about 500,000 households, and one manufacturer were hit simultaneously by destructive attacks [Official]. Power generation and heat supply did not stop.

## 2. Attack Techniques

- At renewable energy substations, the attackers reached RTUs, local HMIs, protection relays and communications equipment, damaged RTU firmware, deleted system files and then ran a wiper. [Official] ([CERT Polska, Energy sector incident report (attack of 2025.12.29) (2026.1)](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/))
- As a result, the plants lost communications and remote control with the distribution system operator, but generation continued. [Official] ([CERT Polska, Energy sector incident report (attack of 2025.12.29) (2026.1)](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/))
- At the CHP plant, the attackers lay dormant for a long time, stole operational information, then deployed a wiper with privileged accounts, but EDR blocked it. [Official] ([CERT Polska, Energy sector incident report (attack of 2025.12.29) (2026.1)](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/))
- Initial access was via vulnerable Fortinet FortiGate devices, and at the CHP plant accounts without two-step authentication were used. [Reported] ([The Hacker News, CERT Polska Details Coordinated Cyber Attacks on 30+ Wind and Solar Farms (2026.1)](https://thehackernews.com/2026/01/poland-attributes-december-cyber.html))
- Hitachi Energy said the affected RTU560 units were running old firmware with default passwords behind a vulnerable firewall. [Reported] ([The Hacker News, CERT Polska Details Coordinated Cyber Attacks on 30+ Wind and Solar Farms (2026.1)](https://thehackernews.com/2026/01/poland-attributes-december-cyber.html))
- CERT Polska saw overlap with the Static Tundra (Berserk Bear) cluster, while ESET linked it to Sandworm based on the wiper (DynoWiper). [Reported] ([BleepingComputer, Sandworm hackers linked to failed wiper attack on Poland's energy systems (2026.1)](https://www.bleepingcomputer.com/news/security/sandworm-hackers-linked-to-failed-wiper-attack-on-polands-energy-systems/))

## 3. Prevention Checkpoints

- **Perimeter devices:** Keep plant and substation VPN devices (FortiGate, etc.) on the latest firmware and do not expose management screens to the internet.
- **OT accounts:** Change RTU and HMI default passwords and put MFA on all remote access accounts.
- **Recovery readiness:** Prepare RTU firmware and configuration backups and on-site manual operation procedures.

## References

- CERT Polska, Energy sector incident report (attack of 2025.12.29) (2026.1): https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/
- The Hacker News, CERT Polska Details Coordinated Cyber Attacks on 30+ Wind and Solar Farms (2026.1): https://thehackernews.com/2026/01/poland-attributes-december-cyber.html
- BleepingComputer, Sandworm hackers linked to failed wiper attack on Poland's energy systems (2026.1): https://www.bleepingcomputer.com/news/security/sandworm-hackers-linked-to-failed-wiper-attack-on-polands-energy-systems/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
