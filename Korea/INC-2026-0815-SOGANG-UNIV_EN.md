# [Incident Record] Sogang University (서강대학교) (single sign-on and portal SAINT)

> Summary: About 180,000 records, student IDs, contact details, encrypted passwords. Single sign-on data leaked through brute force attacks from overseas IPs.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0815-SOGANG-UNIV |
| Target | Sogang University (single sign-on and portal SAINT) |
| Category | Domestic |
| Occurred | 8.11 |
| Disclosed | 8.15 |
| Type | Brute force |
| Damage | About 180,000 records, student IDs, contact details, encrypted passwords |
| Cause | Single sign-on data leaked through brute force attacks from overseas IPs |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 8.11: A brute force attack hit the single sign-on system from unauthorized overseas IPs. [Reported]
- 8.14: The university detected the attack, blocked the IPs, restricted service access and separated the network. [Reported]
- 8.15: Announced the leak of about 180,000 records of current students, graduates, faculty and staff (student ID, name, user ID, affiliation, email, mobile phone, encrypted password) and reported it to the PIPC and the Ministry of Education. [Official]

## 2. Attack Techniques

- Single sign-on data was leaked through a brute force attack from unauthorized external IPs. [Reported] ([Boannews (보안뉴스), Sogang University leaks 180,000 personal data records... includes current students and graduates such as former President Park Geun-hye (2026.8.15)](http://www.boannews.com/news/articleView.html?idxno=145172))
- The attack started on Tuesday (8.11) and the university only became aware of it three days later on Friday (8.14). [Reported] ([Wikitree (위키트리), Sogang University leaks data of 180,000 people, takes three days to detect overseas IP attack (2026.8.16)](https://www.wikitree.co.kr/articles/1152711))

## 3. Prevention Checkpoints

- **Single sign-on (SSO):** Apply login failure limits, overseas IP blocking and MFA.
- **Security monitoring:** Set real-time detection rules for bulk login attempts and query patterns from a single IP to cut the three days it took to detect.
- **User accounts:** Clean up accounts of graduates and students who withdrew, and force a bulk password reset given the leaked hashes.

## References

- Boannews, Sogang University leaks 180,000 personal data records... includes current students and graduates such as former President Park Geun-hye (2026.8.15): http://www.boannews.com/news/articleView.html?idxno=145172
- Wikitree, Sogang University leaks data of 180,000 people, takes three days to detect overseas IP attack (2026.8.16): https://www.wikitree.co.kr/articles/1152711

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
