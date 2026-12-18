# [Incident Record] Cashwalk (캐시워크)

> Summary: 17 people. Brute force on the admin page.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1203-CASHWALK |
| Target | Cashwalk |
| Category | Domestic |
| Occurred | 11.1 |
| Disclosed | 12.3 |
| Type | Account attack |
| Damage | 17 people |
| Cause | Brute force on the admin page |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- November 1, 21:37: The attacker logged in to an externally reachable admin page by brute force and then viewed 18 records via member search. Authentication tokens and push tokens were exposed and could have been used for account takeover [Official].
- November 30: It was discovered 29 days later while reviewing access logs [Official].

## 2. Attack Techniques

- After accessing the admin page at around 21:37 on November 1, the attacker viewed member data for about an hour until around 22:40. [Official] ([Dailysecu (데일리시큐), Cashwalk admin account breach (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209966))
- Of the 18 records viewed, 1 was an internal test account, and 17 members were affected. [Official] ([Dailysecu, Cashwalk admin account breach (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209966))
- Authentication tokens of 16 people, and push tokens and app installation identifiers of 14 people each, were exposed. [Official] ([Dailysecu, Cashwalk admin account breach (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209966))
- The company invalidated the leaked persistent-login tokens and strengthened admin access control. [Official] ([Dailysecu, Cashwalk admin account breach (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209966))
- Whether MFA was applied to admin accounts and whether repeated-login blocking was in operation were not confirmed. [Reported] ([Dailysecu, Cashwalk admin account breach (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209966))

## 3. Prevention Checkpoints

- **Admin page:** Block external access and block repeated login failures.
- **Admin access logs:** Alert immediately on off-hours logins and spikes in member searches.
- **Member search screen:** Do not show authentication tokens or push tokens on admin screens.

## References

- Dailysecu, Cashwalk (2026.12.4): https://www.dailysecu.com/news/articleView.html?idxno=209966

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
