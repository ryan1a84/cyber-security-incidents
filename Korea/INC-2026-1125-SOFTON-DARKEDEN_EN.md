# [Incident Record] Softon Entertainment (소프톤엔터테인먼트) (Dark Eden (다크에덴))

> Summary: Undisclosed, secondary password and OTP history. Website vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1125-SOFTON-DARKEDEN |
| Target | Softon Entertainment (Dark Eden) |
| Category | Domestic Game |
| Occurred | 11.21 |
| Disclosed | 11.25 |
| Type | - |
| Damage | Undisclosed, secondary password and OTP history |
| Cause | Website vulnerability |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- In section 3.8 of the report, this is covered together under the 'NC Dinos · Dark Eden' entry.
- Dark Eden (attacked November 21–23): Through a website vulnerability, even secondary password and OTP change history and password recovery questions and answers were leaked [Official]. Since even authentication-related tables were read, it may have been a web vulnerability that allowed reading the entire member DB [Inferred].

## 2. Attack Techniques

- IDs, names, emails and DI of all members and some login authentication records were leaked. [Official] ([Boannews (보안뉴스), Dark Eden personal data leak (2026.11.25)](https://www.boannews.com/news/articleView.html?idxno=147539))
- Encrypted password change history and 1:1 inquiry history were also leaked. [Official] ([Boannews, Dark Eden personal data leak (2026.11.25)](https://www.boannews.com/news/articleView.html?idxno=147539))
- The company did not disclose the vulnerability type and said only that it had closed the intrusion path and vulnerability. [Official] ([Boannews, Dark Eden personal data leak (2026.11.25)](https://www.boannews.com/news/articleView.html?idxno=147539))

## 3. Prevention Checkpoints

- **Website DB:** Remove authentication table read privileges from the website's DB account. (based on inferred path)
- **Password recovery:** Drop the question-and-answer method and switch to reset via identity verification.

## References

- Boannews, Dark Eden (2026.11.25): https://www.boannews.com/news/articleView.html?idxno=147539

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 · 3.8 · 4.5
