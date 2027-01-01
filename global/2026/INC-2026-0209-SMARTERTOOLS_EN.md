# [Incident Record] SmarterTools (USA)

> Summary: 12 internal Windows servers and a secondary data center breached. Authentication bypass vulnerability in a neglected SmarterMail VM.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0209-SMARTERTOOLS |
| Target | SmarterTools (USA) |
| Category | Overseas |
| Occurred | 1.29 |
| Disclosed | 2.3 |
| Type | Ransomware |
| Damage | 12 internal Windows servers and a secondary data center breached |
| Cause | Authentication bypass vulnerability in a neglected SmarterMail VM |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- SmarterTools, developer of the mail server product SmarterMail, disclosed in a community post on February 3 that its internal network had been breached [Official]. A SmarterMail VM that an employee had set up separately and never updated was the entry point, and the Warlock ransomware group spread via AD to neighboring servers [Reported].

## 2. Attack Techniques

- The intrusion occurred on January 29, and the company said 'we were unaware of one VM an employee had created, and it was not being updated.' [Official] ([BleepingComputer, Hackers breach SmarterTools network using flaw in its own software (2026.2)](https://www.bleepingcomputer.com/news/security/hackers-breach-smartertools-network-using-flaw-in-its-own-software/))
- The entry point was SmarterMail authentication bypass CVE-2026-23760, which allows resetting the administrator password, and CVE-2026-24423, which CISA said is being exploited, was also attempted. [Reported] ([BleepingComputer, Hackers breach SmarterTools network using flaw in its own software (2026.2)](https://www.bleepingcomputer.com/news/security/hackers-breach-smartertools-network-using-flaw-in-its-own-software/))
- The attacker moved laterally via Active Directory, took over 12 Windows servers on the office network and a secondary data center for testing and hosting, and attempted encryption after about a week. [Reported] ([BleepingComputer, Hackers breach SmarterTools network using flaw in its own software (2026.2)](https://www.bleepingcomputer.com/news/security/hackers-breach-smartertools-network-using-flaw-in-its-own-software/))
- ReliaQuest linked Warlock to Storm-2603. EDR blocked the encryption, systems were restored from backup, and the company said customer data was not directly affected. [Reported] ([BleepingComputer, Hackers breach SmarterTools network using flaw in its own software (2026.2)](https://www.bleepingcomputer.com/news/security/hackers-breach-smartertools-network-using-flaw-in-its-own-software/))

## 3. Prevention Checkpoints

- **Asset inventory:** Make VMs that employees spin up on their own appear automatically in the asset inventory, and regularly scan for externally exposed servers outside the inventory.
- **Patching:** For actively exploited vulnerabilities such as authentication bypass, update internal instances first, even for your own product.
- **Lateral movement:** Cut administrative privileges that lead from the mail server to AD, and monitor domain administrator logins on new servers.

## References

- BleepingComputer, Hackers breach SmarterTools network using flaw in its own software (2026.2): https://www.bleepingcomputer.com/news/security/hackers-breach-smartertools-network-using-flaw-in-its-own-software/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks
- SmarterTools, Summary of SmarterTools Breach and SmarterMail CVEs (2026.2.3): https://portal.smartertools.com/community/a97747/summary-of-smartertools-breach-and-smartermail-cves.aspx

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
