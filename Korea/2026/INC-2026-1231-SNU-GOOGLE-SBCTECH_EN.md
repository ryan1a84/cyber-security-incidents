# [Incident Record] Seoul National University (서울대학교) (Google mail, via maintenance vendor SBC Technology)

> Summary: Google mail users: names, emails, affiliation, student or staff status; scale undisclosed. User data leaked through a breach of the maintenance vendor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-SNU-GOOGLE-SBCTECH |
| Target | Seoul National University (서울대학교) (Google mail, via maintenance vendor SBC Technology) |
| Category | Domestic |
| Occurred | 12.30 |
| Disclosed | 12.31 |
| Type | Supply chain (vendor) |
| Damage | Google mail users: names, emails, affiliation, student or staff status; scale undisclosed |
| Cause | User data leaked through a breach of the maintenance vendor |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.30 15:11: User data leaked. Passwords were not included. [Official]
- 12.31: The university posted a notice and reported to the PIPC, KISA and the Ministry of Education. [Official]
- A tracking site puts the abnormal access at 12:01–16:44 on 12.30. The notice does not give this window. [Reported]

## 2. Attack Techniques

- The Google mail maintenance vendor, SBC Technology, was breached first. [Official] ([SNU Information Systems and Technology, Google mail user data leak notice (2026.12.31)](https://my.snu.ac.kr/ctt/bb/bulletin?b=1&p=27227&dm=pr))
- The vendor's admin integration was reportedly abused. How the vendor was breached is undisclosed. [Reported] ([today-leaked, SNU Google mail leak summary (2026.12.31)](https://today-leaked.web.app/breach/snu-googlemail-2026-12/))
- Where we looked: SNU notice, a tracking site. No vendor notice was found.

## 3. Prevention Checkpoints

- **Workspace delegation:** Cut domain-wide delegation and admin rights given to vendors, and remove unused integrations.
- **Other clients of the vendor:** Check directory reads and admin audit logs around 12.30.

## References

- SNU Information Systems and Technology, Google mail user data leak notice (2026.12.31): https://my.snu.ac.kr/ctt/bb/bulletin?b=1&p=27227&dm=pr
- today-leaked, SNU Google mail leak summary (2026.12.31): https://today-leaked.web.app/breach/snu-googlemail-2026-12/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
