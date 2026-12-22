# [Incident Record] Jinhak (진학사) (CATCH (캐치))

> Summary: 7 data types including name, contact, address; scale undisclosed. External hacker accessed a page of a new service (CATCH Campus), vulnerability undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0324-CATCH |
| Target | Jinhak (CATCH) |
| Category | Domestic |
| Occurred | 3.20~3.23 |
| Disclosed | 3.24 |
| Type | Web service intrusion |
| Damage | 7 data types including name, contact, address; scale undisclosed |
| Cause | External hacker accessed a page of a new service (CATCH Campus), vulnerability undisclosed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- External hacker accessed a page of a new service (CATCH Campus), vulnerability undisclosed
- Leak from 3.20 15:15 to 3.23 11:00; detected during monitoring on the morning of 3.23 [Reported]
- The page was taken offline, IPs blocked, security patch applied; reported to KISA and police investigation requested on 3.23 [Reported]
- 3.24 apology notice via homepage and text message; page opened for members to look up which items were exposed [Official]

## 2. Attack Techniques

- The company said a technical flaw in a specific page of the new service was exposed [Official] ([Segye Ilbo (세계일보) 'Recruiting platform CATCH hacking incident' 2026.3.24](https://www.segye.com/newsView/20260324514163))
- The attack began 3.20 (Fri) 15:15 and went undetected over the weekend [Reported] ([Segye Ilbo 'Recruiting platform CATCH hacking incident' 2026.3.24](https://www.segye.com/newsView/20260324514163))
- Around 10 a.m. on 3.23, an employee returning after the weekend found abnormal access logs [Reported] ([Segye Ilbo 'Recruiting platform CATCH hacking incident' 2026.3.24](https://www.segye.com/newsView/20260324514163))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: re-checked the bodies of existing Digital Daily (디지털데일리) and The Ssen News (더쎈뉴스) sources (vulnerability not stated; detected via abnormal access logs); Segye Ilbo 3.24 original; Digital Daily 3.28 Weekly Threat (vulnerability not stated); search: Jinhak CATCH Campus personal data leak cause vulnerability PIPC (no enforcement report); search: CATCH Campus hacking leak circumstances follow-up; Catch Secu article (academy case, unrelated)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by verifying the pre-launch vulnerability review of the new service (CATCH Campus) page.
- **New service:** Connect personal data lookup logs of new pages to real-time alerts.

## References

- Digital Daily, Jinhak CATCH member data leaked in hack (2026.3.24): https://www.ddaily.co.kr/page/view/2026032416232041841
- The Ssen News, CATCH personal data leak… 7 data types excluding password (2026.3.24): https://www.mhns.co.kr/news/articleView.html?idxno=742500
- Segye Ilbo 'Recruiting platform CATCH hacking incident' 2026.3.24: https://www.segye.com/newsView/20260324514163

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
