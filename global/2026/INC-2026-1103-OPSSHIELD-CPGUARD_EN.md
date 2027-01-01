# [Incident Record] Opsshield cPGuard update server (multiple countries)

> Summary: Backdoors on about 2,950 servers; about 7,900 payment records. Commands executed on the license server via a trial account; signing key stolen.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1103-OPSSHIELD-CPGUARD |
| Target | Opsshield cPGuard update server (multiple countries) |
| Category | Overseas |
| Occurred | 11.1 (trial account registered), 11.2 malicious script distributed |
| Disclosed | 11.3 |
| Type | Supply chain |
| Damage | Backdoors on about 2,950 servers; about 7,900 payment records |
| Cause | Commands executed on the license server via a trial account; signing key stolen |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A malicious script was distributed through the update system of server security product cPGuard, planting backdoors on about 2,950 servers [Official].
- /etc/shadow, root SSH keys, MySQL root passwords and shell histories were exfiltrated, and about 7,900 payment records also leaked [Official].

## 2. Attack Techniques

- The attacker created a trial account with a fake identity and executed commands on the license server through payment portal requests. [Official] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- It then stole the update signing key and inserted a malicious script into versions 5.88.12–5.88.19. [Official] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- The company initially explained it as credential theft, then corrected the path in a revised notice. [Reported] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- Version 5.88.26 removed the backdoor, and license keys were reissued. [Official] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))

## 3. Prevention Checkpoints

- **Payment portal:** Separate input validation and permissions so customer portal input cannot lead to internal server commands.
- **Signing keys:** Keep update signing keys on separate hardware such as an HSM so they cannot be extracted from build servers.
- **Distribution monitoring:** Catch updates whose signature is valid but whose contents changed through comparison checks before distribution.

## References

- BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11.5): https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
