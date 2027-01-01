# [Incident Record] MSD Korea (한국MSD) (clinical adjudication platform Judi, via AG MedNet)

> Summary: Judi users: names, emails, hashed passwords, security questions and answers; scale undisclosed. A flaw in an old internet-facing server linked to the platform was exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-MSD-KOREA-JUDI |
| Target | MSD Korea (한국MSD) (clinical adjudication platform Judi, via AG MedNet) |
| Category | Domestic |
| Occurred | 11.6 |
| Disclosed | 12.31 |
| Type | Supply chain (vendor) |
| Damage | Judi users: names, emails, hashed passwords, security questions and answers; scale undisclosed |
| Cause | A flaw in an old internet-facing server linked to the platform was exploited |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 11.6 about 05:31 KST: An outsider entered AG MedNet's Judi and copied account data. [Reported]
- AG MedNet shut the server down and reset all passwords. The rebuilt server is not reachable from the internet. [Reported]
- 12.31: MSD Korea posted a notice. It does not say whether trial participants' medical data leaked. [Reported]

## 2. Attack Techniques

- The attacker used a flaw in an old internet-facing server. The CVE is undisclosed. [Reported] ([CNB News, MSD Korea clinical platform data leak (2026.12.31)](https://www.cnbnews.com/news/articleView.html?idxno=1030966))
- Where we looked: CNB News, a tracking site. No AG MedNet notice was found.

## 3. Prevention Checkpoints

- **Old servers:** List internet-facing servers kept for integrations and shut unused ones.
- **Security questions:** Hash the answers like passwords, or replace them with MFA.

## References

- CNB News, MSD Korea clinical platform data leak (2026.12.31): https://www.cnbnews.com/news/articleView.html?idxno=1030966

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
