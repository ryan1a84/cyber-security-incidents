# [Incident Record] DEUTZ (SerDia engine diagnostic software updates, Germany)

> Summary: Infostealer on 1,000+ devices at hundreds of enterprises. Breached update server pushed malicious scripts.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-DEUTZ-SERDIA |
| Target | DEUTZ (SerDia engine diagnostic software updates, Germany) |
| Category | Overseas |
| Occurred | 12.2 |
| Disclosed | 12.14 |
| Type | Supply chain |
| Damage | Infostealer on 1,000+ devices at hundreds of enterprises |
| Cause | Breached update server pushed malicious scripts |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Malware spread through the update path of SerDia, the engine diagnostic software of German manufacturer DEUTZ. Microsoft estimates more than a thousand devices at hundreds of enterprises were affected. [Reported]
- Microsoft saw the first infections on December 2 and wide distribution on December 3, and published on December 14. Field Effect had warned about the malware on December 4 without establishing the source. [Reported]

## 2. Attack Techniques

- Attackers breached deutz-diagnose.de, which serves updates, placed scripts there and used the same server to receive stolen data. The main corporate domain was not affected. [Reported] ([SecurityWeek, Supply Chain Attack on Engine Manufacturer Impacts Hundreds of Organizations (2026.12)](https://www.securityweek.com/supply-chain-attack-on-engine-manufacturer-impacts-hundreds-of-organizations/))
- The updater dropped VBScript files in the Startup folder that collected browser data, Windows credentials, SSH, AWS and git keys, and VPN and mail settings. [Reported] ([SecurityWeek, Supply Chain Attack on Engine Manufacturer Impacts Hundreds of Organizations (2026.12)](https://www.securityweek.com/supply-chain-attack-on-engine-manufacturer-impacts-hundreds-of-organizations/))
- The collection script was revised and pushed seven times in under two hours, so Microsoft believes the attack was automated with an ARTEX-derived AI framework. [Inferred] ([SecurityWeek, Supply Chain Attack on Engine Manufacturer Impacts Hundreds of Organizations (2026.12)](https://www.securityweek.com/supply-chain-attack-on-engine-manufacturer-impacts-hundreds-of-organizations/))
- Where we looked: SecurityWeek, Field Effect, reports citing the Microsoft Security Blog.

## 3. Prevention Checkpoints

- **Verify update signatures:** Block unsigned updates and scripts even for equipment and diagnostic tools.
- **Isolate service PCs:** Keep business accounts and cloud keys off diagnostic PCs and run them on a separate network.
- **Revoke exposed credentials:** Rebuild affected devices and rotate every password, session and API key used on them.

## References

- SecurityWeek, Supply Chain Attack on Engine Manufacturer Impacts Hundreds of Organizations (2026.12.15): https://www.securityweek.com/supply-chain-attack-on-engine-manufacturer-impacts-hundreds-of-organizations/
- Field Effect, Credential-stealing VBS malware (2026.12.4): https://fieldeffect.com/blog/credential-stealing-vbs-malware-deutz

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
