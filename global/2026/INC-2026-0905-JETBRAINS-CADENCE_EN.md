# [Incident Record] JetBrains Cadence (Czech Republic)

> Summary: An IDE-integrated cloud GPU service was breached through a known, unpatched TeamCity vulnerability, leaking AWS keys and backups. Users told to rotate all secrets.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0905-JETBRAINS-CADENCE |
| Target | JetBrains Cadence (Czech Republic) |
| Category | Overseas |
| Occurred | 8.8 |
| Disclosed | 8.28 |
| Type | Data leak |
| Damage | User data, AWS credentials and full server backups leaked |
| Cause | Exploitation of a server unpatched for a KEV-listed TeamCity vulnerability |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Cadence is a JetBrains-hosted service that runs cloud GPU jobs from a PyCharm plugin. The breach occurred August 8–24; JetBrains disclosed it on August 28 and told users to rotate all secrets used to run Cadence [Official].

## 2. Attack Techniques

- The attacker entered Cadence servers without authentication via a TeamCity deserialization vulnerability (CVE-2026-63077, CVSS 9.8) added to CISA KEV on August 5. [Official] ([The Hacker News, Attackers breached JetBrains Cadence (2026.9)](https://thehackernews.com/2026/09/attackers-breached-jetbrains-cadence.html))
- JetBrains acknowledged the server should have been patched but did not explain why it was not. [Official] ([The Hacker News, Attackers breached JetBrains Cadence (2026.9)](https://thehackernews.com/2026/09/attackers-breached-jetbrains-cadence.html))
- What was taken: usernames, real names, emails, recent access IPs, a full 2024 server backup, AWS IAM credentials including employees', and S3 bucket files. [Official] ([The Hacker News, Attackers breached JetBrains Cadence (2026.9)](https://thehackernews.com/2026/09/attackers-breached-jetbrains-cadence.html))
- The company took the servers down and invalidated all PyCharm plugin tokens, and told users not to trust, and to review, run results and connected repositories from the breach period. [Official] ([The Hacker News, Attackers breached JetBrains Cadence (2026.9)](https://thehackernews.com/2026/09/attackers-breached-jetbrains-cadence.html))

## 3. Prevention Checkpoints

- **CI server patching:** Patch KEV-listed CI/CD product vulnerabilities by a set deadline, including on service servers, not only internal build servers.
- **Cloud keys:** Do not keep long-lived IAM keys on service servers; switch to temporary credentials with least privilege.
- **Backup retention:** Delete old full server backups, or encrypt them and keep them in a separate account.

## References

- The Hacker News, Attackers breached JetBrains Cadence (2026.9.5): https://thehackernews.com/2026/09/attackers-breached-jetbrains-cadence.html
- JetBrains, Security Incident Affecting JetBrains Cadence (2026.8.28, 9.3 update): https://blog.jetbrains.com/pycharm/2026/08/cadence-security-incident-august-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
