# [Incident Record] Tokai City (school tablet accounts, Aichi, Japan)

> Summary: ~1,600 records incl. pupils' names and passwords leaked. Microsoft accounts for school tablets accessed, how is undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-TOKAI-CITY-SCHOOL-ACCOUNTS |
| Target | Tokai City (school tablet accounts, Aichi, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.23 |
| Type | Account takeover |
| Damage | ~1,600 records incl. pupils' names and passwords leaked |
| Cause | Microsoft accounts for school tablets accessed, how is undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Tokai City in Aichi announced on December 23 that Microsoft accounts used on tablets in its elementary and junior high schools had been accessed, leaking about 1,600 records including pupils' names and passwords. [Reported]

## 2. Attack Techniques

- Pupils' Microsoft accounts were the entry point. [Reported] ([NHK, Tokai City schools, 1,600 records leaked through unauthorized access (2026.12)](https://news.web.nhk/newsweb/na/nd-20261223de96264))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([NHK, Tokai City schools, 1,600 records leaked through unauthorized access (2026.12)](https://news.web.nhk/newsweb/na/nd-20261223de96264))
- Where we looked: NHK (only the opening of the article is public).

## 3. Prevention Checkpoints

- **Password lists:** Do not keep pupils' passwords in shared files, and reset every leaked account.
- **School accounts:** Require MFA for staff and admins and limit pupil accounts to school networks and registered devices. (based on inferred path)

## References

- NHK, Tokai City schools, 1,600 records leaked through unauthorized access (2026.12.23): https://news.web.nhk/newsweb/na/nd-20261223de96264

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
