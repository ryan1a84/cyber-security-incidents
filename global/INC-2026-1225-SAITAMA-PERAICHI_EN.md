# [Incident Record] Saitama Prefecture (care workforce programs, via Pasona LifeCare, Japan)

> Summary: About 300 applicants' names, emails and phones possibly leaked. Unauthorized access to Peraichi, a website builder used by the contractor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-SAITAMA-PERAICHI |
| Target | Saitama Prefecture (care workforce programs, via Pasona LifeCare, Japan) |
| Category | Overseas |
| Occurred | 12.25 (reported) |
| Disclosed | 12.25 |
| Type | Supply chain |
| Damage | About 300 applicants' names, emails and phones possibly leaked |
| Cause | Unauthorized access to Peraichi, a website builder used by the contractor |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The prefecture outsourced care workforce programs for fiscal 2022 and 2023 to Pasona LifeCare. Applicant data was kept in Rakuru's Peraichi. [Official]
- 12.25: The contractor reported unauthorized access and a possible leak, and the prefecture disclosed it that day. [Official]
- Event names, names, emails, phones, employers, facility names and addresses are in scope. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The breached system was an external service used by the contractor. [Official] ([Saitama Prefecture, notice on a possible leak in care workforce programs (2026.12.25)](https://www.pref.saitama.lg.jp/a0603/news/news2026122501.html))
- Where we looked: Saitama Prefecture notice.

## 3. Prevention Checkpoints

- **Old applications:** Data from programs two to three years old remained. Get proof of deletion after the project is settled.
- **Form tools:** Check storage location and access rights before collecting personal data with low-cost site builders.

## References

- Saitama Prefecture, notice on a possible leak in care workforce programs (2026.12.25): https://www.pref.saitama.lg.jp/a0603/news/news2026122501.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
