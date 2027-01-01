# [Incident Record] Osaki Electric (smart meter manufacturer, Japan)

> Summary: Smart meter production and shipments halted (3 sites). VPN authentication breached, abusing an account without MFA.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1118-OSAKI-ELECTRIC |
| Target | Osaki Electric (smart meter manufacturer, Japan) |
| Category | Overseas |
| Occurred | 11.15 |
| Disclosed | 11.18 |
| Type | Ransomware |
| Damage | Smart meter production and shipments halted (3 sites) |
| Cause | VPN authentication breached, abusing an account without MFA |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The intrusion began around 1:30 a.m. on November 15, and encryption of some virtual servers was confirmed on November 17. The company issued a first notice on November 18 and a second on the 20th [Official].
- Production systems at the Saitama office and production sites (Iwate Osaki Electric and Osaki Platech) were stopped, halting smart meter production and shipments [Official].
- Metering and communication functions of already installed smart meters were not affected, and backups remained, so recovery is proceeding in stages [Reported].

## 2. Attack Techniques

- The intrusion came through breached authentication on VPN equipment connecting from outside the company to the internal network. [Official] ([ScanNetSecurity, Ransomware attack on Osaki Electric (2026.11.25)](https://scan.netsecurity.ne.jp/article/2026/11/25/56895.html))
- An account without multi-factor authentication (MFA) was reportedly used for the intrusion. [Reported] ([Business+IT (ビジネス+IT), Roundup article on Osaki Electric ransomware damage (2026.11.21)](https://www.sbbit.jp/article/st/188653))
- It took about 57 hours from the first intrusion to confirmation of encryption. [Reported] ([Business+IT, Roundup article on Osaki Electric ransomware damage (2026.11.21)](https://www.sbbit.jp/article/st/188653))
- On November 19, Qilin listed the company on its leak site, and the company acknowledged only that technical information had been posted on the internet. [Claimed] ([Business+IT, Roundup article on Osaki Electric ransomware damage (2026.11.21)](https://www.sbbit.jp/article/st/188653))

## 3. Prevention Checkpoints

- **VPN accounts:** Apply MFA to all VPN access accounts and eliminate MFA-exempt accounts.
- **Access anomalies:** Detect early-morning VPN logins together with subsequent virtualization management access.
- **Production separation:** Separate production systems from the office network and make each site recoverable from backups.

## References

- ScanNetSecurity, Ransomware attack on Osaki Electric (2026.11.25): https://scan.netsecurity.ne.jp/article/2026/11/25/56895.html
- Business+IT, Roundup article on Osaki Electric ransomware damage (2026.11.21): https://www.sbbit.jp/article/st/188653

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
