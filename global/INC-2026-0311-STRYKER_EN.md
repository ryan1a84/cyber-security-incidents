# [Incident Record] Stryker (USA)

> Summary: Global Microsoft environment paralyzed, orders, production and shipments halted. Admin account taken over, then devices wiped via Intune remote wipe (reported).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0311-STRYKER |
| Target | Stryker (USA) |
| Category | Overseas |
| Occurred | 3.11 |
| Disclosed | 3.11 |
| Type | Service outage |
| Damage | Mass remote wipe of managed devices, orders, production and shipments halted |
| Cause | Intune remote wipe abused with a stolen admin account |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Medical device company Stryker said on March 11 that its internal Microsoft environment was halted worldwide by a cyberattack, and filed an SEC 8-K [Official].
- Order processing, production and shipments stopped and it got by with manual orders; major production lines were restarted in sequence only on March 23 [Official].
- Handala, reported to be linked to Iran's Ministry of Intelligence (MOIS), claimed responsibility, and CISA issued an alert on hardening endpoint management systems on March 18 [Reported].

## 2. Attack Techniques

- Employees said Windows and mobile devices managed by the company were remotely wiped early on March 11, and the Entra login page was also defaced. [Reported] ([BleepingComputer, Medtech giant Stryker offline after Iran-linked wiper malware attack (2026.3)](https://www.bleepingcomputer.com/news/security/medtech-giant-stryker-offline-after-iran-linked-wiper-malware-attack/amp/))
- The attacker reportedly took over an existing admin account, created a new Global Administrator account, and used Intune's built-in remote wipe command. [Reported] ([BleepingComputer, CISA warns businesses to secure Microsoft Intune systems after Stryker breach (2026.3)](https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/amp/))
- How the admin account was first obtained was not disclosed. [Reported] ([BleepingComputer, CISA warns businesses to secure Microsoft Intune systems after Stryker breach (2026.3)](https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/amp/))
- The company said the incident was limited to its internal Microsoft environment and was not ransomware, and that the Unit 42 investigation found malicious files used for command execution and covering tracks. [Official] ([Stryker, Customer Updates: Stryker Network Disruption (3.11–3.23 notices) (2026.3)](https://www.stryker.com/de/en/about/news/a-message-to-our-customers-03-2026.html))
- Handala claimed 50TB exfiltrated and 200,000 devices wiped, but this is unconfirmed. [Claimed] ([BleepingComputer, Medtech giant Stryker offline after Iran-linked wiper malware attack (2026.3)](https://www.bleepingcomputer.com/news/security/medtech-giant-stryker-offline-after-iran-linked-wiper-malware-attack/amp/))
- CISA and Microsoft recommended least privilege in Intune role-based access control (RBAC), conditional access and MFA, and multi-admin approval for sensitive actions such as wipes. [Reported] ([BleepingComputer, CISA warns businesses to secure Microsoft Intune systems after Stryker breach (2026.3)](https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/amp/))

## 3. Prevention Checkpoints

- **MDM admin accounts:** Reduce the number of Intune/MDM global admins and apply phishing-resistant MFA and conditional access (based on inferred path).
- **Mass remote wipe:** Turn on multi-admin approval for wipes and RBAC changes, and raise immediate alerts on new global admin creation and mass wipe commands.
- **Business continuity:** Prepare manual procedures and separate recovery accounts so that order and production systems do not stop along with internal identity and MDM outages.

## References

- Stryker, Customer Updates: Stryker Network Disruption (3.11–3.23 notices) (2026.3): https://www.stryker.com/de/en/about/news/a-message-to-our-customers-03-2026.html
- BleepingComputer, Medtech giant Stryker offline after Iran-linked wiper malware attack (2026.3.11): https://www.bleepingcomputer.com/news/security/medtech-giant-stryker-offline-after-iran-linked-wiper-malware-attack/amp/
- BleepingComputer, CISA warns businesses to secure Microsoft Intune systems after Stryker breach (2026.3.19): https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/amp/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
