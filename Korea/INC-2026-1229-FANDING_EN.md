# [Incident Record] Fanding (팬딩) (creator fandom platform)

> Summary: Creator nicknames, member numbers, channel sales; some emails and encrypted passwords; scale undisclosed. List accessed through a flaw; details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-FANDING |
| Target | Fanding (팬딩) (creator fandom platform) |
| Category | Domestic |
| Occurred | 12.22 |
| Disclosed | 12.29 |
| Type | Illegal external access |
| Damage | Creator nicknames, member numbers, channel sales; some emails and encrypted passwords; scale undisclosed |
| Cause | List accessed through a flaw; details undisclosed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.22 morning: An outsider gained illegal access. [Reported]
- The creator list held channel sales as of 12.22 and channel settings. Real names, phone numbers and account numbers were not included. [Reported]
- The company reported to the PIPC and KISA and told people by email, text and message. [Reported]

## 2. Attack Techniques

- The company closed the path and fixed a flaw. It added extra admin authentication and discarded password reset credentials. The type is undisclosed. [Reported] ([Naeoe Economic TV, Fanding data leaked by illegal access (2026.12.30)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029924))
- Where we looked: Naeoe Economic TV, a tracking site.

## 3. Prevention Checkpoints

- **Admin:** Require MFA for admin pages and separate approval for list downloads.
- **Sales figures:** Creators whose sales leaked should watch for fake payout or investment offers.

## References

- Naeoe Economic TV, Fanding data leaked by illegal access (2026.12.30): https://www.nbntv.co.kr/news/articleView.html?idxno=4029924

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
