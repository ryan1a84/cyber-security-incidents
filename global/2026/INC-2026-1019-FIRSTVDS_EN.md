# [Incident Record] FirstVDS (hosting, Russia)

> Summary: Major Russian hosting provider FirstVDS had customer disks secretly copied via a virtualization management vulnerability. Passwords and cloud keys stolen.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1019-FIRSTVDS |
| Target | FirstVDS (hosting, Russia) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.19 |
| Type | Data leak |
| Damage | Customer server disks copied, passwords, cloud keys and wallet files stolen |
| Cause | Exploitation of a vulnerability in the virtualization management platform VMmanager 6 |
| Impact Scale | Medium |
| Attack Cost | High (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Russian hosting provider FirstVDS announced over a weekend that customer data had been stolen [Official].
- Passwords, cloud credentials, configuration files, crypto asset wallets and more were sent to the attacker's server. The number of affected customers was not disclosed [Official].
- It advised notified customers to assume their data was stolen and change passwords and access keys [Official].

## 2. Attack Techniques

- The attacker exploited a vulnerability in ISPsystem's virtualization management platform VMmanager 6; vulnerability details and version were not disclosed. [Official] ([The Record, Hackers steal customer data from major Russian hosting provider FirstVDS (2026.10.19)](https://therecord.media/russia-cyberattack-firstvds-cloud))
- The malware mounted customer disks read-only and copied files without changing them, leaving no traces on the virtual servers. [Official] ([The Record, Hackers steal customer data from major Russian hosting provider FirstVDS (2026.10.19)](https://therecord.media/russia-cyberattack-firstvds-cloud))
- ISPsystem released patches several times, but the company said the vulnerability had not been fully fixed and blocked external access to the management interface. [Official] ([The Record, Hackers steal customer data from major Russian hosting provider FirstVDS (2026.10.19)](https://therecord.media/russia-cyberattack-firstvds-cloud))

## 3. Prevention Checkpoints

- **Virtualization management:** Detach hypervisor and virtualization management interfaces from the internet and expose them only via the management network or VPN.
- **Catch it earlier:** Alert on customer disk mounts, bulk reads and large external transfers on the management platform.
- **Customer guidance:** Advise customers not to keep secrets in plaintext on servers and to use secrets management tools.

## References

- The Record, Hackers steal customer data from major Russian hosting provider FirstVDS (2026.10.19): https://therecord.media/russia-cyberattack-firstvds-cloud

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
