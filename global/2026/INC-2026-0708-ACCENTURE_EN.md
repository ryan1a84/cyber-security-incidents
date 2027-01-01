# [Incident Record] Accenture (액센추어) (US)

> Summary: After a hacker claimed theft of 35GB of source code and Azure keys, the company confirmed "an isolated matter, cause addressed." Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0708-ACCENTURE |
| Target | Accenture (US) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.8 |
| Type | Data leak |
| Damage | Internal repository breach confirmed; theft of 35GB claimed |
| Cause | Claimed unauthorized access to internal source repository; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A hacker posted a sale listing on PwnForums claiming to have taken 35GB from Accenture, and the company acknowledged the matter in response to a SecurityWeek inquiry [Official].
- The company only said "it is an isolated matter and we have addressed the cause" and "there is no impact on operations or service delivery."
- Since what was stolen is the attacker's claim, the impact scale was classified as Small.

## 2. Attack Techniques

- Accenture said, "We are aware of this isolated matter and have addressed its cause." [Official] ([SecurityWeek, Accenture confirms data breach after hacker claims source code theft (2026.07)](https://www.securityweek.com/accenture-confirms-data-breach-after-hacker-claims-source-code-theft/))
- The attacker claimed to have taken Azure access keys and tokens, configuration files, RSA and SSH keys, and source code in early July, and posted screenshots of a private Azure DevOps repository apparently on the accenture.com domain as proof. [Claimed] ([SecurityWeek, Accenture confirms data breach after hacker claims source code theft (2026.07)](https://www.securityweek.com/accenture-confirms-data-breach-after-hacker-claims-source-code-theft/))
- How the data was taken and whether personal information was included have not been confirmed. [Reported] ([SecurityWeek, Accenture confirms data breach after hacker claims source code theft (2026.07)](https://www.securityweek.com/accenture-confirms-data-breach-after-hacker-claims-source-code-theft/))
- Where we looked: SecurityWeek, CM-Alliance July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Find cloud keys and tokens in source repositories and CI/CD, move them to a secrets vault and rotate them.
- **Repository access:** Turn on audit log alerts that detect bulk cloning and exports of private repositories.

## References

- SecurityWeek, Accenture confirms data breach after hacker claims source code theft (2026.7.8): https://www.securityweek.com/accenture-confirms-data-breach-after-hacker-claims-source-code-theft/
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
