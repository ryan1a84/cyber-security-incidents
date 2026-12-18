# [Incident Record] Rakuten Securities (securities, Japan)

> Summary: About 4.41 million records of personal data; about 11.98 million records including login IDs. SQL injection in a staging environment API, missing block on WAF bypass, unmasked production data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1117-RAKUTEN-SEC |
| Target | Rakuten Securities (securities, Japan) |
| Category | Overseas |
| Occurred | 10.27 |
| Disclosed | 11.17 |
| Type | Data leak |
| Damage | About 4.41 million records of personal data; about 11.98 million records including login IDs |
| Cause | SQL injection in a staging environment API, missing block on WAF bypass, unmasked production data |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The company issued its first report on November 17 and its third report on December 4. About 4.41 million records of personal data (about 3.22 million account holders and about 1.19 million non-holders) and about 11.98 million records of branch/customer codes and login IDs were leaked [Official].
- Names, dates of birth, addresses, phone numbers, etc. were included; no leak of login or trading passwords, fraudulent trading, or intrusion into the production DB was confirmed [Official].

## 2. Attack Techniques

- From October 27, an API provided by an external vendor in the verification (staging) environment was attacked. [Official] ([ScanNetSecurity, Rakuten Securities data leak: "raw production data" used in staging environment in violation of rules (2026.12.14)](https://scan.netsecurity.ne.jp/article/2026/12/14/57036.html))
- The API vulnerability was exploited with SQL injection and a malicious program was planted. [Official] ([ScanNetSecurity, Rakuten Securities data leak: "raw production data" used in staging environment in violation of rules (2026.12.14)](https://scan.netsecurity.ne.jp/article/2026/12/14/57036.html))
- A WAF was in place, but some environments lacked a setting to block access that bypassed the WAF, and monitoring and firewalls in the staging environment were weaker than production standards. [Official] ([ScanNetSecurity, Rakuten Securities data leak: "raw production data" used in staging environment in violation of rules (2026.12.14)](https://scan.netsecurity.ne.jp/article/2026/12/14/57036.html))
- On November 8 the attacker moved from the staging environment into the internal network, and exfiltrated data on November 11 and 15–16. It was detected on November 16 and all staging servers were taken down. [Official] ([ScanNetSecurity, Rakuten Securities data leak: "raw production data" used in staging environment in violation of rules (2026.12.14)](https://scan.netsecurity.ne.jp/article/2026/12/14/57036.html))
- Unmasked production data was being used in the staging environment without the exception approval procedure. [Official] ([ScanNetSecurity, Rakuten Securities data leak: "raw production data" used in staging environment in violation of rules (2026.12.14)](https://scan.netsecurity.ne.jp/article/2026/12/14/57036.html))

## 3. Prevention Checkpoints

- **Staging environment APIs:** Apply the same WAF and firewall standards as production to staging APIs, and block WAF bypass paths.
- **Test data:** Use only masked or pseudonymized data in staging, and enforce exception approval for bringing in production data.
- **Network separation:** Block and monitor traffic from the staging environment into the internal network.

## References

- ScanNetSecurity, Rakuten Securities data leak: "raw production data" used in staging environment in violation of rules (2026.12.14): https://scan.netsecurity.ne.jp/article/2026/12/14/57036.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
