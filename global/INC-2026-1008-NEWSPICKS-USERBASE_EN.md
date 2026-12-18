# [Incident Record] Uzabase (유저베이스) (NewsPicks, Japan)

> Summary: Unauthorized access to an internal admin tool at NewsPicks' operator; concern over member data leak. Scale and path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1008-NEWSPICKS-USERBASE |
| Target | Uzabase (NewsPicks, Japan) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.8 |
| Type | Data leak |
| Damage | Concern over leak of member names, emails, workplaces and partial card numbers (scale under investigation) |
| Cause | Unauthorized access to an internal admin tool; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Uzabase, operator of the business news service NewsPicks, disclosed unauthorized access to an internal admin tool [Official].
- Member names, emails, workplaces, addresses, phone numbers and partial card numbers may have leaked; the number affected is under investigation [Official].
- The compromised server was taken offline [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- How the admin tool was accessed was not disclosed. [Reported] ([Impress Watch, Data leaks keep coming: Lawson, Skyticket, Daiichikosho and others (2026.10.9)](https://www.watch.impress.co.jp/docs/news/2147072.html))
- Where we looked: Impress Watch report summarizing the company's announcement.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking whether the internal admin tool is externally exposed, and MFA and IP restrictions on accounts that access it.
- **Admin tool permissions:** Cut the permission to download customer data from the admin tool to the fewest people and keep download records.

## References

- Impress Watch, Data leaks keep coming: Lawson, Skyticket, Daiichikosho and others (2026.10.9): https://www.watch.impress.co.jp/docs/news/2147072.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
