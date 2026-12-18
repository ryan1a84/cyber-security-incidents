# [Incident Record] Times Car (타임즈카) (Japan)

> Summary: Data of 6.6 million car sharing member accounts and images of identity documents such as driver's licenses leaked. Intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0925-TIMES-CAR |
| Target | Times Car (Japan) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 9.25 |
| Type | Data leak |
| Damage | 6.6 million member accounts, driver's license images etc. leaked |
| Cause | External intrusion, intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Times Car is a Japanese car sharing and rental car service. It announced the breach on September 25 and confirmed data theft on the 28th [Official]. External access continued from early September until it was blocked on September 26 [Official]. Card information was not affected [Official].

## 2. Attack Techniques

- A third party accessed the system from early September, and the company blocked the unauthorized access on September 26. [Official] ([BleepingComputer, Times Car confirms data breach affecting 6.6 million user accounts (2026.9)](https://www.bleepingcomputer.com/news/security/times-car-confirms-data-breach-affecting-66-million-user-accounts/))
- Affected are about 6.6 million accounts of current and former members and corporate members: name, address, date of birth, contact info, driver's license info, identity document images, passwords in non-recoverable form, and linked service IDs. [Official] ([BleepingComputer, Times Car confirms data breach affecting 6.6 million user accounts (2026.9)](https://www.bleepingcomputer.com/news/security/times-car-confirms-data-breach-affecting-66-million-user-accounts/))
- One roundup states about 1.6 million identity documents were accessed. [Reported] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026))
- The intrusion method and vulnerability type are undisclosed. Where we looked: BleepingComputer, Privacy Guides weekly roundup, CM Alliance September roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external paths and administrator accounts that reach the member DB and the identity document image store.
- **Long-term access detection:** Since the access lasted nearly 3 weeks, set a separate alert for bulk lookups of identity document images.

## References

- BleepingComputer, Times Car confirms data breach affecting 6.6 million user accounts (2026.9.28): https://www.bleepingcomputer.com/news/security/times-car-confirms-data-breach-affecting-66-million-user-accounts/
- Privacy Guides, Data Breach Roundup (Sep 25 - Oct 1, 2026) (2026.10.2): https://www.privacyguides.org/news/2026/10/02/data-breach-roundup-sep-25-oct-1-2026/
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
