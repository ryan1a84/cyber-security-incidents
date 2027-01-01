# [Incident Record] Jainwon (자인원) (HR tools H.Place, Hiring Solution S, H.Performance)

> Summary: Resumes, military service, aptitude tests and staff appraisals; scale undisclosed. Outsider accessed three services; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-JAINWON |
| Target | Jainwon (자인원) (HR tools H.Place, Hiring Solution S, H.Performance) |
| Category | Domestic |
| Occurred | 11.12–12.16 |
| Disclosed | 12.24 |
| Type | Unauthorized access |
| Damage | Resumes, military service, aptitude tests and staff appraisals; scale undisclosed |
| Cause | Outsider accessed three services; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- H.Place leaked about 04:00 on 11.12 and Hiring Solution S about 09:00 on 11.13. Both were noticed on 12.16. [Reported]
- 12.16 14:43–16:35: Goals, results and appraisals leaked from H.Performance. [Reported]
- H.Place also exposed payment records and admin account data. The notice was reported on 12.24. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([NBN TV, Three Jainwon services accessed without authorization (2026.12.24)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029710))
- The company blocked attack IPs and stopped further deletion of data. Recovery is under way. [Reported] ([NBN TV, Three Jainwon services accessed without authorization (2026.12.24)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029710))
- Where we looked: NBN TV, H.Place notice list (no leak notice).

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check accounts, servers and keys shared by the three services.
- **Resumes:** Delete applicant files on a schedule once hiring ends.
- **Detection:** Two leaks went unseen for over a month. Alert on bulk reads and deletes.

## References

- NBN TV, Three Jainwon services accessed without authorization (2026.12.24): https://www.nbntv.co.kr/news/articleView.html?idxno=4029710

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
