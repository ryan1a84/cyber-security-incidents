# [Incident Record] Zeabur (developer hosting platform, presumably Taiwan)

> Summary: A second breach in two months exposed 320,000 accounts and 3.2 million environment variables, ultimately ending the service. Non-expiring admin tokens were the root cause.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1020-ZEABUR |
| Target | Zeabur (developer hosting platform, presumably Taiwan) |
| Category | Overseas |
| Occurred | 10.14 |
| Disclosed | 10.20 |
| Type | Data leak |
| Damage | 320,000 accounts and 3.2 million environment variables exposed; decision to shut down the service |
| Cause | Reuse of plaintext admin credentials and cloud keys leaked in the August breach |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Deployment and hosting platform Zeabur disclosed a second breach on October 14–15 and announced it would shut down the service [Official].
- 321,810 accounts and more than 3.2 million environment variables on shared clusters across 9 regions were exposed [Official].
- Renewals are blocked from December 1 and all servers will be taken down by December 31 [Official].

## 2. Attack Techniques

- The first breach in August began with a vulnerability in a customer's NextChat app and went through a weakly isolated internal network to AWS credentials and the production DB. [Reported] ([BleepingComputer, Zeabur shutting down after second security breach in two months (2026.10.20)](https://www.bleepingcomputer.com/news/security/zeabur-shutting-down-after-second-security-breach-in-two-months/))
- In October the attacker used leaked admin credentials and cloud keys to take over, in turn, the shared hosting clusters, dedicated servers, internal systems and the production DB. [Official] ([BleepingComputer, Zeabur shutting down after second security breach in two months (2026.10.20)](https://www.bleepingcomputer.com/news/security/zeabur-shutting-down-after-second-security-breach-in-two-months/))
- The admin token had no expiry and had not been rotated since January 2024, and the admin portal was open to the outside. Credentials were not encrypted either. [Official] ([BleepingComputer, Zeabur shutting down after second security breach in two months (2026.10.20)](https://www.bleepingcomputer.com/news/security/zeabur-shutting-down-after-second-security-breach-in-two-months/))
- Traces were found of root logins to 101 GCP servers, SSH keys added to 50, and 16 copies of customer disks attached to attacker VMs. [Official] ([BleepingComputer, Zeabur shutting down after second security breach in two months (2026.10.20)](https://www.bleepingcomputer.com/news/security/zeabur-shutting-down-after-second-security-breach-in-two-months/))

## 3. Prevention Checkpoints

- **Key rotation after a breach:** After the first breach, revoke and reissue all admin tokens and cloud keys and give them expiry dates.
- **Admin portal:** Remove the admin portal from external exposure and require MFA for admin access.
- **Customer isolation:** Separate customer apps from the internal management network so that one customer app's vulnerability cannot spread to the whole platform.

## References

- BleepingComputer, Zeabur shutting down after second security breach in two months (2026.10.20): https://www.bleepingcomputer.com/news/security/zeabur-shutting-down-after-second-security-breach-in-two-months/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
