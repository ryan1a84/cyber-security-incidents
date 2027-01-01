# [Incident Record] KERIS (한국교육학술정보원) (RISS academic research service)

> Summary: About 550,000 members, 21 fields including disability status and guardian data. Web shell uploaded through a flaw, then member data queried.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-KERIS-RISS |
| Target | KERIS (한국교육학술정보원) (RISS academic research service) |
| Category | Domestic |
| Occurred | 12.24 |
| Disclosed | 12.28 |
| Type | Malware infection |
| Damage | About 550,000 members, 21 fields including disability status and guardian data |
| Cause | Web shell uploaded through a flaw, then member data queried |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.24 00:09: A web shell was uploaded to the site. [Reported]
- 12.24 21:39 to 12.25 00:18: 18 member fields and 3 social login fields were taken. [Reported]
- 12.26 19:38: The education ministry's security center detected it. The leak was found early on 12.27 and reported to the PIPC on 12.28. [Reported]
- Passwords were one-way hashed. The headcount comes from Nocut News and is not in the notice. [Reported]

## 2. Attack Techniques

- The attacker uploaded a web shell through a flaw, then queried and took member data. [Reported] ([Nocut News, 550,000 RISS users hit by hack (2026.12.29)](https://www.nocutnews.co.kr/news/6628515))
- The IP traced to China, which may only be a relay. [Reported] ([Nocut News, 550,000 RISS users hit by hack (2026.12.29)](https://www.nocutnews.co.kr/news/6628515))
- Where we looked: Nocut News, Boannews, Naeoe Economic TV. The original RISS notice could not be read.

## 3. Prevention Checkpoints

- **Uploads:** Block script execution in upload folders and alert on file changes. Detection here took about two and a half days.
- **Sensitive data:** Collect disability status only when needed and encrypt it separately.

## References

- Nocut News, 550,000 RISS users hit by hack (2026.12.29): https://www.nocutnews.co.kr/news/6628515
- Boannews, RISS member and social login data leak (2026.12.29): https://www.boannews.com/news/articleView.html?idxno=148324
- Naeoe Economic TV, RISS malware insertion confirmed (2026.12.29): https://www.nbntv.co.kr/news/articleView.html?idxno=4029898

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
