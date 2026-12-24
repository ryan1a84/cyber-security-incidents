# [Incident Record] Myongji Hospital (명지병원) (mobile program)

> Summary: Test lists (without results) and appointment times of some patients; scale undisclosed. Leak through a mobile program; cause under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-MYONGJI-HOSPITAL |
| Target | Myongji Hospital (명지병원) (mobile program) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.18 |
| Type | Unauthorized access |
| Damage | Test lists (without results) and appointment times of some patients; scale undisclosed |
| Cause | Leak through a mobile program; cause under investigation |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.18: A notice in the hospital director's name came out and was reported on 12.19. [Reported]
- The program was blocked and authorities were told. Affected patients were notified individually. [Reported]

## 2. Attack Techniques

- The hospital said it will recheck security of all externally linked systems. [Reported] ([NBNTV (내외경제TV), Myongji Hospital leaks test lists and appointment times of some patients (2026.12.19)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029379))
- The intrusion method and flaw type are undisclosed. [Reported] ([NBNTV (내외경제TV), Myongji Hospital leaks test lists and appointment times of some patients (2026.12.19)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029379))
- Where we looked: NBNTV (내외경제TV).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Verify on the server that each mobile lookup belongs to the logged-in patient.
- **Test lists:** Test names alone can reveal a condition, so protect them like medical records.

## References

- NBNTV (내외경제TV), Myongji Hospital leaks test lists and appointment times of some patients (2026.12.19): https://www.nbntv.co.kr/news/articleView.html?idxno=4029379

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
