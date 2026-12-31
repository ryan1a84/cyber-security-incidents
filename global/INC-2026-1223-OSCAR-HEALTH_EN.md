# [Incident Record] Oscar Health (health insurer, US)

> Summary: About 8.1 million people: names, SSNs, diagnoses, insurance claims. Three cases: employee account misuse, fake provider sign-ups, stolen logins.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-OSCAR-HEALTH |
| Target | Oscar Health (health insurer, US) |
| Category | Overseas |
| Occurred | 11.22 |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | About 8.1 million people: names, SSNs, diagnoses, insurance claims |
| Cause | Three cases: employee account misuse, fake provider sign-ups, stolen logins |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 11.22–11.23: An employee account was misused to copy member data. [Reported]
- 11.24: The company found fraudulently registered provider accounts that looked up eligibility data and even filed fake claims. [Reported]
- About 12.12: Stolen logins of providers, brokers and members were found in use on its portals. Notices began on 12.23. [Reported]
- Texans alone number 1,584,789. The company has not said whether the three cases are related. [Reported]

## 2. Attack Techniques

- The logins in the third case leaked from outside sources. How the employee account was taken over is undisclosed. [Reported] ([SecurityWeek, Oscar Health Data Breaches Impact 8.1 Million People (2026.12.30)](https://www.securityweek.com/oscar-health-data-breach-impacts-8-1-million-people/))
- Where we looked: SecurityWeek. The company notice did not open.

## 3. Prevention Checkpoints

- **Sign-up checks:** Give lookup rights to providers only after license and phone checks.
- **Portal logins:** Turn on MFA for member, broker and provider portals.
- **Bulk copying:** Set a daily limit on members one employee account can read.

## References

- SecurityWeek, Oscar Health Data Breaches Impact 8.1 Million People (2026.12.30): https://www.securityweek.com/oscar-health-data-breach-impacts-8-1-million-people/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
