# [Incident Record] Hanwha Systems (한화시스템) (ICT division internal network)

> Summary: Names, contact details and internal email of up to 1,700 ICT employees. Unauthorized access to the internal network via an external access account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1030-HANWHA-SYSTEMS |
| Target | Hanwha Systems (ICT division internal network) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.30 |
| Type | Unauthorized access abusing an external access account |
| Damage | Names, contact details and internal email of up to 1,700 ICT employees |
| Cause | Unauthorized access to the internal network via an external access account |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.30: Hanwha Systems said it confirmed signs of unauthorized access to the internal network via an ICT division external access account. [Reported]
- 10.30: It said basic HR information such as some employees' names, contact details and internal emails was leaked, and information of up to 1,700 people was accessible, but the actual scope is under investigation. It explained there were no signs of resident registration number or password leaks. [Reported]
- 10.30: It said it reported immediately to the relevant authorities and that the defense affiliates are unrelated to this leak. [Reported]

## 2. Attack Techniques

- The attacker accessed the internal network using an ICT division external access account. How the account was obtained and who the attacker was were not disclosed. [Reported] ([SBS Biz, Hanwha Systems ICT division employee data leaked… "defense and finance affiliates unrelated" (2026.10.30)](https://biz.sbs.co.kr/amp/article/20000343418))

## 3. Prevention Checkpoints

- **External access accounts:** Enforce multi-factor authentication (MFA) on all VPN and remote access accounts, and clean up unused, departed-employee and vendor accounts.
- **Detection:** Set real-time alerts for abnormal times, locations and bulk queries on external access accounts, and keep HR DB access records separately.
- **Reducing damage:** Separate the path from the external access zone to the HR and contact DBs, and reduce the query scope to the minimum needed for work.

## References

- SBS Biz, Hanwha Systems ICT division employee data leaked… "defense and finance affiliates unrelated" (2026.10.30): https://biz.sbs.co.kr/amp/article/20000343418

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
