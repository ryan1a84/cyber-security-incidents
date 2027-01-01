# [Incident Record] FortiBleed FortiGate account takeover (194 countries)

> Summary: Admin and VPN accounts of about 87,000 FortiGate devices exposed. Leaked-credential stuffing and hash cracking, leading to ransomware initial access.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0613-FORTIBLEED |
| Target | FortiBleed FortiGate account takeover (194 countries) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 6.13 |
| Type | Compromise campaign |
| Damage | Admin and VPN accounts of about 87,000 FortiGate devices exposed |
| Cause | Stuffing of leaked and infostealer credentials, offline cracking of device hashes |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On June 13, security researcher Bob Diachenko first disclosed a dataset containing credentials for about 74,000 FortiGate firewalls [Reported].
- Organizations in 194 countries and more than 21,600 domains were included [Reported].
- On October 6, the FBI and the US Secret Service (USSS) jointly warned that attacks were continuing, citing SOCRadar's count of more than 86,600 compromised devices [Official].
- Access obtained this way passed through initial access brokers to the INC/Lynx and Payload ransomware families [Official].

## 2. Attack Techniques

- Accounts from earlier Fortinet leak dumps and infostealer logs were reused, with credential stuffing and password spraying against SSL VPN portals. [Official] ([FBI/USSS, FortiBleed Operations Continue Targeting Exposed Systems Leading to Reports of Lockouts (2026.10.6)](https://www.ic3.gov/CSA/2026/261006.pdf))
- Hashes were extracted from the FortiOS user DB and cracked offline on distributed GPU clusters (Hashcat, Hashtopolis); the legacy SHA-256 storage scheme made cracking easier. [Official] ([FBI/USSS, FortiBleed Operations Continue Targeting Exposed Systems Leading to Reports of Lockouts (2026.10.6)](https://www.ic3.gov/CSA/2026/261006.pdf))
- There were 1.16 billion login attempts against about 320,000 devices, and the dataset is believed to come from FortiGate configuration files. [Reported] ([Recorded Future, FortiBleed Campaign Exposing Credentials for 73,932 FortiGate Systems (2026.6.24)](https://www.recordedfuture.com/blog/critical-fortibleed-campaign))
- Even on upgraded devices, legacy hashes remained until an admin logged in again. [Reported] ([Arctic Wolf, Active FortiBleed Campaign Impacting Fortinet Devices Across 194 Countries (2026.6.17)](https://arcticwolf.com/resources/blog/active-fortibleed-campaign-impacting-fortinet-devices-across-194-countries/))
- After intrusion, the attackers created new accounts and changed or deleted the original admin account password, locking out administrators. [Official] ([FBI/USSS, FortiBleed Operations Continue Targeting Exposed Systems Leading to Reports of Lockouts (2026.10.6)](https://www.ic3.gov/CSA/2026/261006.pdf))

## 3. Prevention Checkpoints

- **Management and VPN access:** Close internet-facing management interfaces and apply phishing-resistant MFA to VPN and admin accounts.
- **Hash storage:** Switch to PBKDF2 on FortiOS 7.2.11 or later, remove legacy hashes, then reset passwords.
- **Account review:** Delete unfamiliar admin accounts and REST API keys, and compare configurations against a known-good copy.

## References

- Recorded Future, FortiBleed Campaign Exposing Credentials for 73,932 FortiGate Systems (2026.6.24): https://www.recordedfuture.com/blog/critical-fortibleed-campaign
- Arctic Wolf, Active FortiBleed Campaign Impacting Fortinet Devices Across 194 Countries (2026.6.17): https://arcticwolf.com/resources/blog/active-fortibleed-campaign-impacting-fortinet-devices-across-194-countries/
- FBI/USSS, FortiBleed Operations Continue Targeting Exposed Systems Leading to Reports of Lockouts (2026.10.6): https://www.ic3.gov/CSA/2026/261006.pdf

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
