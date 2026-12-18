# [Incident Record] ConnectWise Cloud Backup → M365 tenants (multiple countries)

> Summary: At least 162 M365 tenants breached (Huntress), over 2,250 targeted. Direct tenant authentication with a customer-approved backup app secret, a path not covered by MFA.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1017-CONNECTWISE-CLOUD-BACKUP |
| Target | ConnectWise Cloud Backup → M365 tenants (multiple countries) |
| Category | Overseas |
| Occurred | 10.13~10.15 |
| Disclosed | 10.17 |
| Type | Supply chain |
| Damage | At least 162 M365 tenants breached (Huntress), over 2,250 targeted |
| Cause | Direct tenant authentication with a customer-approved backup app secret, a path not covered by MFA |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- ConnectWise halted its Cloud Backup (formerly SkyKick) service at 05:01 UTC on October 17, and the same day administrators reported unauthorized access to M365 tenants [Official].
- According to Huntress, at least 162 tenants were breached, and it was reported that the attacker targeted more than 2,250 tenants (not a confirmed breach count) [Reported].
- There were scripted login attempts on October 13–14, and on October 15 Microsoft saw unauthorized authentication attempts from the same IPs [Reported].

## 2. Attack Techniques

- The attacker used the Cloud Backup app's secret to authenticate directly as the app itself. Because it was not a user login, MFA did not apply. [Reported] ([BleepingComputer, Hackers breach Microsoft 365 tenants via ConnectWise supply-chain attack (2026.10.17)](https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-365-tenants-via-connectwise-supply-chain-attack/))
- It accessed mail, OneDrive, SharePoint and Teams with the permissions already granted to the app. [Reported] ([BleepingComputer, Hackers breach Microsoft 365 tenants via ConnectWise supply-chain attack (2026.10.17)](https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-365-tenants-via-connectwise-supply-chain-attack/))
- In about 50 tenants the app assigned itself the Exchange administrator role, and in one it even obtained Global Administrator. [Reported] ([BleepingComputer, Hackers breach Microsoft 365 tenants via ConnectWise supply-chain attack (2026.10.17)](https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-365-tenants-via-connectwise-supply-chain-attack/))
- How the vendor secret was obtained has not been revealed. [Reported] ([BleepingComputer, Hackers breach Microsoft 365 tenants via ConnectWise supply-chain attack (2026.10.17)](https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-365-tenants-via-connectwise-supply-chain-attack/))
- Reporting on an FBI alert cited this attack as an ARTEX case. [Reported] ([BleepingComputer, FBI warns ARTEX AI hacking tool is powering global cyberattacks (2026.11.15)](https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/))

## 3. Prevention Checkpoints

- **Approved app permissions:** Remove broad permissions such as Directory.ReadWrite.All from third-party apps and grant only the scope needed.
- **Service principal monitoring:** Alert immediately on service principal sign-ins and on new secrets or role assignments.
- **Containment order:** Disabling the app alone leaves existing tokens, so revoke tokens and secrets as well.

## References

- BleepingComputer, Hackers breach Microsoft 365 tenants via ConnectWise supply-chain attack (2026.10.17): https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-365-tenants-via-connectwise-supply-chain-attack/
- BleepingComputer, FBI warns ARTEX AI hacking tool is powering global cyberattacks (2026.11.15): https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
