# [Incident Record] Hankan (한칸) (event equipment rental platform)

> Summary: Customer data and vendors' settlement accounts, incl. decryption config file. DB and decryption config file exfiltrated via a server misconfiguration.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1122-HANKAN |
| Target | Hankan (event equipment rental platform) |
| Category | Domestic |
| Occurred | 11.20 |
| Disclosed | 11.22 |
| Type | Exploitation of server misconfiguration |
| Damage | Customer data and vendors' settlement accounts, incl. decryption config file |
| Cause | DB and decryption config file exfiltrated via a server misconfiguration |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-19 |

## 1. Incident Overview

- 11.20: Around 1:20 p.m. (vendor service) and 2:24 p.m. (shopping mall), an external attacker exfiltrated the database; the company noticed around 7:40 p.m. [Reported]
- 11.22: The company posted a notice on its website. [Official/Reported]
- Leaked: members' names, emails, mobile numbers, encrypted passwords and business registration numbers; non-member order customers' event details, installation addresses, on-site contacts and floor plans; refund customers' account numbers; some resident registration numbers (2 people); and vendors' settlement accounts. The total number of records was not disclosed. [Reported]
- Settlement accounts were encrypted, but the decryption config file leaked too, so they were treated as leaked in plain text. No settlement account was registered or changed during the incident, the company said. [Reported]

## 2. Attack Techniques

- The attacker exploited a server misconfiguration to take the DB together with the security config file used to decrypt the DB and encrypted data. The type of misconfiguration was not disclosed. [Reported] ([Dailysecu, Event equipment rental platform 'Hankan' hacked… customer data and vendors' settlement accounts leaked (2026.12.18)](https://www.dailysecu.com/news/articleView.html?idxno=210351))
- Unauthorized accounts and fake posts were created during the attack. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210351))
- The company suspended the service, invalidated passwords and sessions, and replaced key security keys. [Reported]

## 3. Prevention Checkpoints

- **Configuration checks:** Before every deployment, check production servers for exposed debug and admin paths and config files.
- **Key separation:** Do not keep decryption keys alongside the DB and app servers; separate them with a key management service (KMS).
- **Settlement account protection:** Require extra authentication and change alerts for settlement account changes.

## References

- Dailysecu (데일리시큐), Event equipment rental platform 'Hankan' hacked… customer data and vendors' settlement accounts leaked (2026.12.18): https://www.dailysecu.com/news/articleView.html?idxno=210351

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
