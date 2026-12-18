# [Incident Record] JAXA (Earth observation data publication system, Japan)

> Summary: Some information leak confirmed; scale undisclosed. Unknown account created on an authentication server after web server reconnaissance.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-JAXA-EO-DATA |
| Target | JAXA (Earth observation data publication system, Japan) |
| Category | Overseas |
| Occurred | 11.18 |
| Disclosed | 11.24 |
| Type | Data leak |
| Damage | Some information leak confirmed; scale undisclosed |
| Cause | Unknown account created on an authentication server after web server reconnaissance |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On November 24, the Japan Aerospace Exploration Agency (JAXA) announced unauthorized access to its Earth observation data publication system [Official].
- It confirmed some information leaked but did not disclose the number of records [Reported].

## 2. Attack Techniques

- From 10:20 to around 13:00 on November 18, there was web server traffic that appeared to be network reconnaissance. [Official] ([ScanNetSecurity, Unauthorized access to JAXA Earth observation data publication system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/30/56929.html))
- Around 13:15, an account unknown to operators appeared on the authentication server, and login attempts on a network switch failed. [Official] ([ScanNetSecurity, Unauthorized access to JAXA Earth observation data publication system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/30/56929.html))
- The initial intrusion method was not disclosed. [Reported] ([ScanNetSecurity, Unauthorized access to JAXA Earth observation data publication system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/30/56929.html))

## 3. Prevention Checkpoints

- **Public web server:** Cut or minimize communication between the data publication web server and internal authentication servers (based on inferred path).
- **Account creation:** Raise immediate alerts on new account creation on authentication servers.

## References

- ScanNetSecurity, Unauthorized access to JAXA Earth observation data publication system (2026.11.30): https://scan.netsecurity.ne.jp/article/2026/11/30/56929.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
