# [Incident Record] Lee & Lee Country Club (리앤리컨트리클럽) (website)

> Summary: About 100,000 customers; IDs, passwords, contact numbers, addresses, etc. Malware inserted into the website (North Korean hacking group suspected), discovered through police notification.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0418-LEE-N-LEE-CC |
| Target | Lee & Lee Country Club (website) |
| Category | Domestic |
| Occurred | 2025.10.21 |
| Disclosed | 4.18 |
| Type | Malware inserted into website |
| Damage | About 100,000 customers; IDs, passwords, contact numbers, addresses, etc. |
| Cause | Malware inserted into the website (North Korean hacking group suspected), discovered through police notification |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 2025.10.21: A hacker inserted malware into the website. [Reported]
- 4.17: The Korean National Police Agency's Security Cyber Investigation Division (경찰청 안보사이버수사과), while tracking a North Korean hacking group, notified the golf club of the leak, which was the first time the club learned of it. [Reported]
- 4.18: Through a website notice and text messages, the club announced the leak of names, dates of birth, gender, IDs, passwords, contact numbers, emails and addresses. [Reported]
- 4.27: Affected customers were reported to be estimated at about 100,000. [Reported]

## 2. Attack Techniques

- On October 21, 2025, a hacker inserted malware into the website and stole member information. [Reported] ([SBS Biz, Personal data of 100,000 people stolen from Gapyeong golf course… which one? (2026.4.27)](https://biz.sbs.co.kr/amp/article/20000306761))
- Police are weighing the possibility that a North Korean hacking group was responsible, and detected the leak while tracking major North Korean groups. [Reported] ([SBS Biz, Personal data of 100,000 people stolen from Gapyeong golf course… which one? (2026.4.27)](https://biz.sbs.co.kr/amp/article/20000306761))

## 3. Prevention Checkpoints

- **Website:** Block file changes on the web server (web shell or script insertion) with integrity checks, and audit bulletin board and upload vulnerabilities. (based on inferred path)
- **Detection:** Since the club was unaware for nearly half a year until outside notification, put in place detection of web server file changes and outbound transfers.
- **Damage reduction:** Store passwords with a secure hash and prompt all members to change their passwords.

## References

- SBS Biz, Personal data of 100,000 people stolen from Gapyeong golf course… which one? (2026.4.27): https://biz.sbs.co.kr/amp/article/20000306761

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
