# [Incident Record] Government messenger Tchap (France)

> Summary: Names, emails and affiliations of 73,467 civil servants exposed. Public chat rooms harvested with a single hijacked account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0608-FRANCE-TCHAP |
| Target | Government messenger Tchap (France) |
| Category | Overseas |
| Occurred | 6.7 |
| Disclosed | 6.8 |
| Type | Data leak |
| Damage | Names, emails and affiliations of 73,467 civil servants exposed |
| Cause | Public chat room data harvested with a hijacked account |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On Tchap, the French civil servants' work messenger, public chat room information was harvested in bulk with a single hijacked account [Official].
- Operator DINUM disclosed it and reported to the data protection authority CNIL.
- Private conversations were protected by encryption, but unencrypted public rooms were left wide open [Official].

## 2. Attack Techniques

- DINUM disclosed it on June 8; the National Cybersecurity Agency (ANSSI) detected the breach the day before. [Official] ([BleepingComputer, French govt messaging service breached in account hijacking attack (2026.6)](https://bleepingcomputer.com/news/security/french-govt-messaging-service-breached-in-account-hijacking-attack))
- The attacker gained access with a hijacked user account, and DINUM found and blocked this account, cutting off persistent access. [Official] ([BleepingComputer, French govt says Tchap breach affected over 73,000 accounts (2026.6)](https://bleepingcomputer.com/news/security/french-govt-says-tchap-breach-affected-over-73-000-accounts))
- Names, emails, affiliated organizations and avatars were collected from unencrypted public chat rooms. [Official] ([BleepingComputer, French govt says Tchap breach affected over 73,000 accounts (2026.6)](https://bleepingcomputer.com/news/security/french-govt-says-tchap-breach-affected-over-73-000-accounts))
- Of about 825,000 registered users, 73,467 (under 9%) were affected. [Official] ([BleepingComputer, French govt says Tchap breach affected over 73,000 accounts (2026.6)](https://bleepingcomputer.com/news/security/french-govt-says-tchap-breach-affected-over-73-000-accounts))
- The attacker claimed to have obtained an education sector account through social engineering, and also to have obtained LDAP credentials hardcoded in a tax authority PowerShell script. [Claimed] ([BleepingComputer, French govt messaging service breached in account hijacking attack (2026.6)](https://bleepingcomputer.com/news/security/french-govt-messaging-service-breached-in-account-hijacking-attack))
- The claim of taking about 650,000 messages and 13.5GB of documents and media was not confirmed. [Claimed] ([BleepingComputer, French govt messaging service breached in account hijacking attack (2026.6)](https://bleepingcomputer.com/news/security/french-govt-messaging-service-breached-in-account-hijacking-attack))

## 3. Prevention Checkpoints

- **Account hijacking:** Enforce MFA and device authentication for government messenger logins, and separately verify account recovery requests that may be social engineering.
- **Bulk queries:** Detect and block requests in which one account sweeps many public rooms in a short time.
- **Credentials in scripts:** Find and revoke LDAP accounts embedded in shared scripts. (based on inferred path)

## References

- BleepingComputer, French govt messaging service breached in account hijacking attack (2026.6.9): https://bleepingcomputer.com/news/security/french-govt-messaging-service-breached-in-account-hijacking-attack
- BleepingComputer, French govt says Tchap breach affected over 73,000 accounts (2026.6.12): https://bleepingcomputer.com/news/security/french-govt-says-tchap-breach-affected-over-73-000-accounts

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
