# [Incident Record] Sunshine Coast Council (Queensland, Australia)

> Summary: About 3,000 internal files accessed; no evidence of personal data access. Employee gave device access to a caller posing as IT help desk.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-SUNSHINE-COAST-COUNCIL |
| Target | Sunshine Coast Council (Queensland, Australia) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.18 |
| Type | Voice phishing |
| Damage | About 3,000 internal files accessed; no evidence of personal data access |
| Cause | Employee gave device access to a caller posing as IT help desk |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.18: The council disclosed that a staff device was entered through voice phishing. Most files were internal procedures. [Reported]
- Databases were not affected. Police were notified. [Reported]

## 2. Attack Techniques

- The attacker posed as the IT help desk and got the employee to allow device access. [Reported] ([Glasshouse Country & Maleny News, Scammer breaches 3000 council files (2026.12.18)](https://gcnews.com.au/scammer-posing-as-it-helpdesk-breaches-3000-council-files/))
- Where we looked: Glasshouse Country & Maleny News.

## 3. Prevention Checkpoints

- **Remote support tools:** Allow only approved tools and turn off built-in ones such as Quick Assist.
- **Help desk:** Have staff hang up and call back on the internal number.

## References

- Glasshouse Country & Maleny News, Scammer breaches 3000 council files (2026.12.18): https://gcnews.com.au/scammer-posing-as-it-helpdesk-breaches-3000-council-files/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
