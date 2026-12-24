# [Incident Record] Segye Ilbo (세계일보) (recruiting system)

> Summary: Name, contact, photo, education, military, disability and veteran status of applicants since 2016.9; scale undisclosed. Entry through a flaw in the company website; recruiting DB taken.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1202-SEGYE-RECRUIT |
| Target | Segye Ilbo (세계일보) (recruiting system) |
| Category | Domestic |
| Occurred | 11.21–12.02 |
| Disclosed | 12.02 |
| Type | Website flaw exploited |
| Damage | Name, contact, photo, education, military, disability and veteran status of applicants since 2016.9; scale undisclosed |
| Cause | Entry through a flaw in the company website; recruiting DB taken |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 11.21: First intrusion. The attacker reached the recruiting admin page on the evening of 12.1 and took the applicant DB early on 12.2. [Reported]
- 12.2: Noticed and blocked in the morning, then reported to the PIPC and KISA. Applicants were emailed on 12.4. [Reported]
- Drafts that were only saved also leaked. The company said it deleted data within a year of hiring, but records remained on the server. [Reported]

## 2. Attack Techniques

- The attacker entered through a flaw in the company website and moved on to the recruiting admin page and DB. The flaw type is undisclosed. [Reported] ([Media Today, Segye Ilbo leaks ten years of applicant data (2026.12.06)](https://www.mediatoday.co.kr/news/articleView.html?idxno=338961))
- Where we looked: Media Today, Kukinews.

## 3. Prevention Checkpoints

- **Website and recruiting system:** Separate the company website from the recruiting server and open admin pages only internally.
- **Deletion check:** After deleting on screen, confirm nothing remains in the DB or backups.

## References

- Media Today, Segye Ilbo leaks ten years of applicant data (2026.12.06): https://www.mediatoday.co.kr/news/articleView.html?idxno=338961
- Kukinews, Segye Ilbo leak includes saved drafts of applications (2026.12.04): https://www.kukinews.com/article/view/kuk202612040193

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
