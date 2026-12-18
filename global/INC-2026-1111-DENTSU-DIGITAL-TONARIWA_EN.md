# [Incident Record] Dentsu Digital TONARIWA (marketing platform, Japan)

> Summary: Personal data leak confirmed at 2 client companies; service temporarily suspended. Login with leaked admin account credentials followed by privilege escalation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1111-DENTSU-DIGITAL-TONARIWA |
| Target | Dentsu Digital TONARIWA (marketing platform, Japan) |
| Category | Overseas |
| Occurred | Undisclosed (detected 11.10) |
| Disclosed | 11.11 |
| Type | Supply chain |
| Damage | Personal data leak confirmed at 2 client companies; service temporarily suspended |
| Cause | Login with leaked admin account credentials followed by privilege escalation |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Dentsu Digital disclosed unauthorized access to its marketing platform TONARIWA on November 11 and issued a second report the next day [Official].
- Personal data leaks were confirmed at 2 client companies, and clients such as Persol Career issued notices one after another [Reported].

## 2. Attack Techniques

- A third party entered the system infrastructure with leaked admin account credentials and escalated privileges. [Official] ([ScanNetSecurity, Unauthorized access to Dentsu Digital "TONARIWA" (2nd report) (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/24/56878.html))
- Logs showed traces of some system data being moved externally, and the service was temporarily suspended. [Official] ([ScanNetSecurity, Unauthorized access to Dentsu Digital "TONARIWA" (2nd report) (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/24/56878.html))
- How the credentials were leaked was not disclosed. [Reported] ([ScanNetSecurity, Unauthorized access to Dentsu Digital "TONARIWA" (2nd report) (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/24/56878.html))

## 3. Prevention Checkpoints

- **Admin accounts:** Apply MFA to platform infrastructure admin accounts and revoke them immediately based on leaked-credential monitoring.
- **Privilege escalation:** Raise real-time alerts on permission changes to admin accounts.
- **Client separation:** Separate each client's data so it cannot be read with another client's permissions.

## References

- ScanNetSecurity, Unauthorized access to Dentsu Digital "TONARIWA" (2nd report) (2026.11.24): https://scan.netsecurity.ne.jp/article/2026/11/24/56878.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
