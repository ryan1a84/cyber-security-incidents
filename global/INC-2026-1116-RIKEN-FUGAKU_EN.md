# [Incident Record] RIKEN (supercomputer Fugaku operations system, Japan)

> Summary: Possible leak of user authentication data, up to 4,597 people (reported). Unauthorized access to the Fugaku operations system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-RIKEN-FUGAKU |
| Target | RIKEN (supercomputer Fugaku operations system, Japan) |
| Category | Overseas |
| Occurred | 11.12 |
| Disclosed | 11.16 |
| Type | Data leak |
| Damage | Possible leak of user authentication data, up to 4,597 people (reported) |
| Cause | Unauthorized access to the Fugaku operations system, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The RIKEN Center for Computational Science announced unauthorized access to the operations system of the supercomputer Fugaku on November 16 [Official].
- Information registered in the user authentication system may have been exfiltrated; reports cited up to 4,597 people and the system being taken offline [Reported].

## 2. Attack Techniques

- There was unauthorized access to the operations system on November 12, and the announcement also covered the Rikyu (理究) system. [Official] ([ScanNetSecurity, 理化学研究所 スーパーコンピュータ「富岳」運用系への不正アクセス (Unauthorized access to RIKEN supercomputer "Fugaku" operations system) (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/20/56862.html))
- Fugaku was taken offline, and up to 4,597 users were affected. [Reported] ([Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12)](https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: ScanNetSecurity article, Cyber Management Alliance November roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing login nodes accessed by external researchers and authentication system accounts.
- **Shared-use accounts:** Apply MFA and expiry management to external user accounts.

## References

- ScanNetSecurity, 理化学研究所 スーパーコンピュータ「富岳」運用系への不正アクセス (Unauthorized access to RIKEN supercomputer "Fugaku" operations system) (2026.11.20): https://scan.netsecurity.ne.jp/article/2026/11/20/56862.html
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
