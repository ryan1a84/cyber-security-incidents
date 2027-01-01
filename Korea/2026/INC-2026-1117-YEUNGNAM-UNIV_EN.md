# [Incident Record] Yeungnam University (영남대학교) (library ebook and career websites)

> Summary: Students' student IDs, names, departments and emails; scale undisclosed. Library and career websites hacked; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1117-YEUNGNAM-UNIV |
| Target | Yeungnam University (library ebook and career websites) |
| Category | Domestic |
| Occurred | 11.16 |
| Disclosed | 11.17 |
| Type | Website hack |
| Damage | Students' student IDs, names, departments and emails; scale undisclosed |
| Cause | Library and career websites hacked; intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.16: Between 10 a.m. and noon, the library e-book (ebook) website and the career website were hit by a hacking attack. [Reported]
- 11.17: The university posted a 'Notice and apology regarding personal data leak from the library ebook and career website hack' on its website, stating that student IDs, names, departments, emails, etc. were leaked. No leak of unique identifiers such as resident registration numbers was confirmed, and the number affected is under investigation. [Reported]
- 11.17: The university decided to isolate and block the breached web pages and introduce forced password changes and two-factor login. [Reported]

## 2. Attack Techniques

- The initial intrusion path, and whether the two systems were breached through the same vulnerability or one was used to reach the other, were not confirmed. [Reported] ([Dailysecu (데일리시큐), Yeungnam University library and career websites hacked… student personal data leaked (2026.11.17)](https://www.dailysecu.com/news/articleView.html?idxno=209577))
- No link was confirmed to hacker 'KimJEN''s claim of leaks from 31 universities or to the Webcash research administration system breach. [Reported] ([Dailysecu, Yeungnam University library and career websites hacked… student personal data leaked (2026.11.17)](https://www.dailysecu.com/news/articleView.html?idxno=209577))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu original article; no company notice or regulator links in the article body

## 3. Prevention Checkpoints

- **Cause undisclosed:** Add on-campus outsourced and external-solution websites (e-book, career) to the asset inventory, and apply the same password policy and two-factor authentication as the university's integrated authentication.
- **Cause undisclosed:** For external websites that take student data from the academic DB, pass only the required fields, and correlate web firewall and DB access logs to detect bulk lookups and dumps.

## References

- Dailysecu, Yeungnam University library and career websites hacked… student personal data leaked (2026.11.17): https://www.dailysecu.com/news/articleView.html?idxno=209577

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
