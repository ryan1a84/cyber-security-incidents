# [Incident Record] Hyundai Ezwel (현대이지웰) (welfare mall member information lookup API)

> Summary: Members' names, dates of birth, gender, contact numbers and emails; scale being confirmed. Abnormal external access to the member information lookup API.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1030-HYUNDAI-EZWEL |
| Target | Hyundai Ezwel (welfare mall member information lookup API) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.30 |
| Type | Abnormal API access |
| Damage | Members' names, dates of birth, gender, contact numbers and emails; scale being confirmed |
| Cause | Abnormal external access to the member information lookup API |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.30: Hyundai Ezwel posted an apology saying personal information was leaked after abnormal external access to its member information lookup API. [Reported]
- 10.30: The company said the leaked items were name, date of birth, gender, mobile phone number and email, and that the exact scale of damage was being confirmed. [Reported]
- 10.31: The company announced individual notification of affected customers, a 24-hour dedicated call center, and a policy of full compensation where damage is confirmed. [Reported]

## 2. Attack Techniques

- The company said member information was extracted through abnormal external calls to the member information lookup API. Whether it was an authentication bypass or missing authorization checks was not disclosed. [Reported] ([Daily Byte (데일리바이트) (citing Yonhap News and Newspim), Hyundai Ezwel apologizes for personal information leak via API hack (2026.10.30)](https://www.mydailybyte.com/littlebit/news/a5e82504-dff5-4177-a2e3-93d88757024b))

## 3. Prevention Checkpoints

- **Member information lookup API:** Enforce caller authentication and object-level authorization checks (IDOR prevention) on the server, and reduce response fields to the minimum needed on screen. (based on inferred path)
- **Detection:** Set thresholds on API call volume per account/IP and on sequential ID lookup patterns, and block and alert when exceeded.
- **Damage reduction:** Identify affected people from logs, notify them individually, and warn them about smishing impersonating the welfare mall.

## References

- Daily Byte (citing Yonhap News and Newspim), Hyundai Ezwel apologizes for personal information leak via API hack (2026.10.30): https://www.mydailybyte.com/littlebit/news/a5e82504-dff5-4177-a2e3-93d88757024b

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
