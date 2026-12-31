# [Incident Record] Saitama and Nara Prefectures (care workforce programs, via Pasona LifeCare, Japan)

> Summary: Applicants' names and contacts possibly leaked: about 300 in Saitama, 1,057 in Nara. Unauthorized access to Peraichi, a website builder used by the contractor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-SAITAMA-PERAICHI |
| Target | Saitama and Nara Prefectures (care workforce programs, via Pasona LifeCare, Japan) |
| Category | Overseas |
| Occurred | 12.25 (reported) |
| Disclosed | 12.25 |
| Type | Supply chain |
| Damage | Applicants' names and contacts possibly leaked: about 300 in Saitama, 1,057 in Nara |
| Cause | Unauthorized access to Peraichi, a website builder used by the contractor |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- The prefecture outsourced care workforce programs for fiscal 2022 and 2023 to Pasona LifeCare. Applicant data was kept in Rakuru's Peraichi. [Official]
- 12.25: The contractor reported unauthorized access and a possible leak, and the prefecture disclosed it that day. [Official]
- Event names, names, emails, phones, employers, facility names and addresses are in scope. [Official]
- 12.28: Nara Prefecture said data of 1,057 applicants for fiscal 2022 disability welfare training may also have leaked, including medical history for two. An unauthorized login to Pasona LifeCare's Peraichi account was found on 12.18. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The breached system was an external service used by the contractor. [Official] ([Saitama Prefecture, notice on a possible leak in care workforce programs (2026.12.25)](https://www.pref.saitama.lg.jp/a0603/news/news2026122501.html))
- Where we looked: Saitama Prefecture notice.

## 3. Prevention Checkpoints

- **Old applications:** Data from programs two to three years old remained. Get proof of deletion after the project is settled.
- **Form tools:** Check storage location and access rights before collecting personal data with low-cost site builders.

## References

- Saitama Prefecture, notice on a possible leak in care workforce programs (2026.12.25): https://www.pref.saitama.lg.jp/a0603/news/news2026122501.html
- Nara Prefecture, Possible leak of disability welfare training applicants' data (2026.12.28): https://www.pref.nara.lg.jp/n067/p015064.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
