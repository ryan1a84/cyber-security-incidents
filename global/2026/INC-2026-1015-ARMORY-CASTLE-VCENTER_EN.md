# [Incident Record] BeyondTrust → vCenter Zero-Day Chain Armory Castle (Multiple Countries)

> Summary: Number and sectors of victim organizations undisclosed. Entry via a remote support appliance zero-day, chained to a vCenter authentication bypass zero-day.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1015-ARMORY-CASTLE-VCENTER |
| Target | BeyondTrust → vCenter Zero-Day Chain Armory Castle (Multiple Countries) |
| Category | Overseas |
| Occurred | Early September |
| Disclosed | 10.15 |
| Type | Intrusion campaign |
| Damage | Number and sectors of victim organizations undisclosed |
| Cause | Remote support appliance zero-day → credential theft → vCenter authentication bypass zero-day |
| Impact Scale | Small |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A report on October 15 revealed that China-linked espionage group Armory Castle (formerly UNC5221) exploited a BeyondTrust Remote Support zero-day (CVE-2026-102764) [Reported].
- On November 19, VMware disclosed a vCenter authentication bypass zero-day (CVE-2026-123890) used by the same group. Exploitation confirmed by forensics dates from early September [Reported].
- The number and sectors of victim organizations were not disclosed.

## 2. Attack Techniques

- After breaching BeyondTrust Remote Support appliances with a zero-day, the attacker stole credentials and secrets and used them for internal reconnaissance. [Reported] ([Dark Reading, China's 'Armory Castle' Lays Siege to VMware vCenter Zero-Day (2026.11.20)](https://www.darkreading.com/cyberattacks-data-breaches/china-armory-castle-vmware-vcenter-zero-day))
- The attacker found VMware ports with Nmap and planted web shells (SLIMSAVAGE, CAGEMATCH) on internal Linux appliances without EDR to gain root. [Reported] ([The Cyber Express, ARMORY CASTLE Uses A VCenter Zero-Day After CVE-2026-102764 (2026.11.20)](https://thecyberexpress.com/armory-castle-unc5221/))
- Because vCenter SRP authentication used predictable UUIDv1 time values, the attacker obtained session keys and created admin sessions without authentication. [Reported] ([Dark Reading, China's 'Armory Castle' Lays Siege to VMware vCenter Zero-Day (2026.11.20)](https://www.darkreading.com/cyberattacks-data-breaches/china-armory-castle-vmware-vcenter-zero-day))
- Using the BONESAW tool, the attacker extracted the vCenter directory DB and SAML signing keys, created SSO admin accounts, and bypassed MFA with Golden SAML. The attacker then went on to take ESXi and NTDS from guest VM disks. [Reported] ([The Cyber Express, ARMORY CASTLE Uses A VCenter Zero-Day After CVE-2026-102764 (2026.11.20)](https://thecyberexpress.com/armory-castle-unc5221/))

## 3. Prevention Checkpoints

- **Remote support appliances:** Upgrade BeyondTrust Remote Support to BT26-05 or later and reduce exposure of the admin interface.
- **vCenter:** Open vCenter management ports (2012, etc.) only within the management network and apply the CVE-2026-123890 patch.
- **EDR blind spots:** Separately check Linux appliances without EDR for SUID changes and new web shells.

## References

- Dark Reading, China's 'Armory Castle' Lays Siege to VMware vCenter Zero-Day (2026.11.20): https://www.darkreading.com/cyberattacks-data-breaches/china-armory-castle-vmware-vcenter-zero-day
- The Cyber Express, ARMORY CASTLE Uses A VCenter Zero-Day After CVE-2026-102764 (2026.11.20): https://thecyberexpress.com/armory-castle-unc5221/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
