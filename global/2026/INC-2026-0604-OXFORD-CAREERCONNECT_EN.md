# [Incident Record] University of Oxford (Careers Platform CareerConnect, UK)

> Summary: Names, emails and encrypted passwords leaked. Exploitation of a vulnerability at platform outsourced operator Group GTI.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0604-OXFORD-CAREERCONNECT |
| Target | University of Oxford (Careers Platform CareerConnect, UK) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.4 |
| Type | Data leak |
| Damage | Names, emails, encrypted passwords; scale undisclosed |
| Cause | Exploitation of a vulnerability at outsourced operator Group GTI |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Group GTI, the outsourced operator running Oxford's careers platform CareerConnect, was breached and user data went out [Official].
- For accounts not using SSO—alumni, research staff and recruiting companies—even encrypted passwords were leaked [Reported].
- Separately from the Canvas (Instructure) case in the same June, two outsourced services were breached in a row in one term [Reported].

## 2. Attack Techniques

- A vulnerability on the outsourced GTI side was exploited, and GTI said it patched it. The vulnerability type is undisclosed. [Reported] ([Cybernews, Oxford University careers platform hit by third-party data breach (2026.6)](https://cybernews.com/news/oxford-university-careers-platform-breach/))
- Leaked items are names, emails, and encrypted passwords of non-SSO accounts. Uploaded files, counseling records and financial information were not included. [Official] ([Cybernews, Oxford University careers platform hit by third-party data breach (2026.6)](https://cybernews.com/news/oxford-university-careers-platform-breach/))
- GTI said the purpose of the attack appears to be collecting account data for follow-up phishing. [Reported] ([Cybernews, Oxford University careers platform hit by third-party data breach (2026.6)](https://cybernews.com/news/oxford-university-careers-platform-breach/))
- The university said there were no traces of a breach of its own systems, and required the affected users to change their passwords at next login. [Official] ([Cybernews, Oxford University careers platform hit by third-party data breach (2026.6)](https://cybernews.com/news/oxford-university-careers-platform-breach/))

## 3. Prevention Checkpoints

- **Outsourced platform accounts:** Require login only via the university SSO for external outsourced services too, so no separate passwords are kept at the outsourced processor.
- **Outsourced processor vulnerabilities:** Include vulnerability notification deadlines and submission of regular inspection results in contracts.
- **Follow-up phishing:** Immediately send affected users a warning about impersonation emails and filter related keywords at the university mail gateway.

## References

- Cybernews, Oxford University careers platform hit by third-party data breach (2026.6.6): https://cybernews.com/news/oxford-university-careers-platform-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
