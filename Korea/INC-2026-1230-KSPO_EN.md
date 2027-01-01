# [Incident Record] Korea Sports Promotion Foundation KSPO (국민체육진흥공단) (main website)

> Summary: Instructors' encrypted resident numbers, addresses, payments; scholarship and reward recipients; scale undisclosed. Outside intrusion into the main website; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1230-KSPO |
| Target | Korea Sports Promotion Foundation KSPO (국민체육진흥공단) (main website) |
| Category | Domestic |
| Occurred | 12.27 |
| Disclosed | 12.30 |
| Type | Web service intrusion |
| Damage | Instructors' encrypted resident numbers, addresses, payments; scholarship and reward recipients; scale undisclosed |
| Cause | Outside intrusion into the main website; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.27: The website was breached; a system check confirmed the leak. [Reported]
- Scholarship and reward recipients lost names, sport, birth dates and athlete numbers. [Reported]
- Public participation menu users lost names, contacts, emails and DI values. [Reported]
- A tracking site dates the notice 12.30. Press coverage began 12.31. [Reported]

## 2. Attack Techniques

- The path, flaw type and how the resident numbers were encrypted are undisclosed. [Reported] ([Naeoe Economic TV, KSPO personal data leak (2026.12.31)](https://www.nbntv.co.kr/news/articleView.html?idxno=4030060))
- Where we looked: Naeoe Economic TV, a tracking site. The KSPO notice did not open.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Find payment records stored in the website database and separate them.
- **Resident numbers:** Delete resident numbers once payment is done unless the law requires keeping them.

## References

- Naeoe Economic TV, KSPO personal data leak (2026.12.31): https://www.nbntv.co.kr/news/articleView.html?idxno=4030060
- today-leaked, KSPO leak summary (2026.12.31): https://today-leaked.web.app/breach/kspo-2026-12/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
