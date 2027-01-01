# [Incident Record] Swiss Federal Office of Information Technology, Systems and Telecommunication (FOITT/BIT) (SharePoint server, Switzerland)

> Summary: About 200 account credentials stolen in a federal government SharePoint server breach. External access blocked, then server reinstalled.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0806-SWISS-BIT-SHAREPOINT |
| Target | Swiss Federal Office of Information Technology, Systems and Telecommunication (FOITT/BIT) (SharePoint server, Switzerland) |
| Category | Overseas |
| Occurred | 7.28 |
| Disclosed | 8.6 |
| Type | Vulnerability exploitation |
| Damage | About 200 account credentials stolen |
| Cause | Inferred exploitation of a SharePoint vulnerability patched in July |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A SharePoint server operated by the Swiss Federal Office of Information Technology, Systems and Telecommunication (BIT) was breached and login credentials of about 200 accounts were stolen [Official].
- There are no signs yet of data leakage beyond credentials, and it said classified and sensitive personal data cannot be uploaded to this platform in the first place [Official].

## 2. Attack Techniques

- Abnormal behavior on the SharePoint server was found on July 28, and on July 31 it was confirmed that credentials of multiple accounts had been stolen. [Official] ([BleepingComputer, Swiss government SharePoint breach compromises 200 accounts (2026.8)](https://www.bleepingcomputer.com/news/security/swiss-government-sharepoint-breach-compromised-200-accounts/))
- BIT believes a SharePoint vulnerability fixed in Microsoft's July 2026 Patch Tuesday was used. [Official] ([BleepingComputer, Swiss government SharePoint breach compromises 200 accounts (2026.8)](https://www.bleepingcomputer.com/news/security/swiss-government-sharepoint-breach-compromised-200-accounts/))
- Candidates mentioned are the actively exploited privilege escalation CVE-2026-56164 and remote code execution CVE-2026-50522, but which one has not been confirmed. [Reported] ([BleepingComputer, Swiss government SharePoint breach compromises 200 accounts (2026.8)](https://www.bleepingcomputer.com/news/security/swiss-government-sharepoint-breach-compromised-200-accounts/))
- After blocking external access, patching, and resetting passwords, the server was reinstalled, and it is investigating with the Federal Office for Cyber Security and Microsoft. [Official] ([BleepingComputer, Swiss government SharePoint breach compromises 200 accounts (2026.8)](https://www.bleepingcomputer.com/news/security/swiss-government-sharepoint-breach-compromised-200-accounts/))

## 3. Prevention Checkpoints

- **SharePoint:** Apply regular patches immediately to externally exposed on-premises SharePoint, and block external access until applied. (based on inferred path)
- **Catching it earlier:** Right after a patch is released, separately hunt for traces of web shells and machine key theft.
- **Reducing damage:** Do not just patch a breached server; reinstall it and change all related account passwords.

## References

- BleepingComputer, Swiss government SharePoint breach compromised 200 accounts (2026.8.6): https://www.bleepingcomputer.com/news/security/swiss-government-sharepoint-breach-compromised-200-accounts/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
