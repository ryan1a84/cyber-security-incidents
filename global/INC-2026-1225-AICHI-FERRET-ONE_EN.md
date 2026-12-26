# [Incident Record] Aichi Prefecture (digital skills training, via contractor div and ferret One, Japan)

> Summary: Up to 264 training applicants' names, emails, employers and phones possibly leaked. Unauthorized access to ferret One, a marketing platform used by the contractor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-AICHI-FERRET-ONE |
| Target | Aichi Prefecture (digital skills training, via contractor div and ferret One, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.25 |
| Type | Supply chain |
| Damage | Up to 264 training applicants' names, emails, employers and phones possibly leaked |
| Cause | Unauthorized access to ferret One, a marketing platform used by the contractor |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The prefecture outsourced an SME digital training project to div, which used Basic's ferret One to manage customers. [Official]
- 12.21: Basic announced the unauthorized access. 12.24: The prefecture was told of a possible leak. [Official]
- Names, emails, companies, titles, phones and inquiry records are in scope. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The breached system was an external platform used by the contractor. [Official] ([Aichi Prefecture, notice on a possible leak at a contractor (2026.12.25)](https://www.pref.aichi.jp/press-release/unauthorized-access.html))
- Where we looked: Aichi Prefecture notice. Basic's own notice was not obtained.

## 3. Prevention Checkpoints

- **Subcontracted tools:** Get the names of external services where contractors store applicant data at contract time.
- **Delete applications:** Require deletion from marketing platforms once the project ends.

## References

- Aichi Prefecture, notice on a possible leak at a contractor (2026.12): https://www.pref.aichi.jp/press-release/unauthorized-access.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
