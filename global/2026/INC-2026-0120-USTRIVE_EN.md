# [Incident Record] UStrive (USA)

> Summary: Logged-in users could view 238,000 records of other members. Missing authorization on GraphQL.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0120-USTRIVE |
| Target | UStrive (USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.20 |
| Type | Data exposure |
| Damage | 238,000 member records (including minors) viewable |
| Cause | Missing object-level authorization on a GraphQL endpoint |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A flaw came to light at US nonprofit mentoring site UStrive that let anyone who simply logged in view other members' personal information [Reported]. Because its main users are high school and college students, minors' information was included.

## 2. Attack Techniques

- The GraphQL endpoint hosted on Amazon was vulnerable, so a logged-in user could see other members' data just by looking at responses in the browser's developer tools. [Reported] ([TechCrunch, UStrive security lapse exposed personal data of its users, including children (2026.1)](https://techcrunch.com/2026/01/20/ustrive-security-lapse-exposed-personal-data-of-its-users-including-children/))
- Exposed items were names, emails, phone numbers and private input information, and in some cases even gender and date of birth. [Reported] ([TechCrunch, UStrive security lapse exposed personal data of its users, including children (2026.1)](https://techcrunch.com/2026/01/20/ustrive-security-lapse-exposed-personal-data-of-its-users-including-children/))
- The tipster confirmed at least 238,000 records at the time of discovery. [Reported] ([TechCrunch, UStrive security lapse exposed personal data of its users, including children (2026.1)](https://techcrunch.com/2026/01/20/ustrive-security-lapse-exposed-personal-data-of-its-users-including-children/))
- The CTO said the fix was complete but did not answer whether users were notified or whether unauthorized viewing was checked. [Reported] ([TechCrunch, UStrive security lapse exposed personal data of its users, including children (2026.1)](https://techcrunch.com/2026/01/20/ustrive-security-lapse-exposed-personal-data-of-its-users-including-children/))

## 3. Prevention Checkpoints

- **GraphQL authorization:** Add object-level authorization in every resolver that checks the relationship between the requester and the queried target.
- **Minimize responses:** Remove fields not needed on screen from responses, and turn off schema introspection in production.
- **Anomalous lookup detection:** Raise an alert when one account views many member profiles in succession.

## References

- TechCrunch, UStrive security lapse exposed personal data of its users, including children (2026.1): https://techcrunch.com/2026/01/20/ustrive-security-lapse-exposed-personal-data-of-its-users-including-children/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
