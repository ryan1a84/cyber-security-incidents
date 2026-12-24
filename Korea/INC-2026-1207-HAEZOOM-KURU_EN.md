# [Incident Record] Haezoom and Kuru (해줌·쿠루) (energy services)

> Summary: Customer email, phone and address; business API tokens and plant addresses; KEPCO Power Planner logins; scale undisclosed. Abnormal outside access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-HAEZOOM-KURU |
| Target | Haezoom and Kuru (해줌·쿠루) (energy services) |
| Category | Domestic |
| Occurred | 12.04 |
| Disclosed | 12.07 |
| Type | Unauthorized access |
| Damage | Customer email, phone and address; business API tokens and plant addresses; KEPCO Power Planner logins; scale undisclosed |
| Cause | Abnormal outside access; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.4: Abnormal outside access occurred and was noticed the same day. [Reported]
- 12.7: A notice was posted. KEPCO Power Planner IDs and passwords collected through 2025 are included. Resident numbers and payment data are not. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([GlobalE (글로벌E) report (2026.12.19)](https://www.globale.co.kr/news/articleView.html?idxno=42351))
- Where we looked: GlobalE (글로벌E) report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check access logs of the customer DB and API token store first.
- **Third-party passwords:** Do not collect passwords for other services. Revoke all stored tokens.

## References

- GlobalE (글로벌E) report (2026.12.19): https://www.globale.co.kr/news/articleView.html?idxno=42351

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
