# [Incident Record] Kobe City bulky waste online booking (contractor S-Pool Glocal, Japan)

> Summary: Applicant names, addresses and phones possibly leaked; online booking stopped. Contractor database server accessed; link to an earlier reported flaw under review.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-KOBE-CITY-BULKY-WASTE |
| Target | Kobe City bulky waste online booking (contractor S-Pool Glocal, Japan) |
| Category | Overseas |
| Occurred | 12.22 detected |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | Applicant names, addresses and phones possibly leaked; online booking stopped |
| Cause | Contractor database server accessed; link to an earlier reported flaw under review |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 22 Kobe City was told by its contractor S-Pool Glocal of unauthorized access to a database server and a possible leak, and it stopped online booking. Phone and fax booking continue. [Official]
- Applicant names, addresses and phone numbers, plus collection dates, items, quantities and fees are in scope. The system holds no card, bank or My Number data, and the count is still under investigation. [Official]

## 2. Attack Techniques

- In early December the company that develops and maintains the system reported a vulnerability. A patch was applied, and the follow-up investigation found traces of access on the database server on December 22. [Official] ([S-Pool Glocal, notice on unauthorized access to the Kobe booking system (2026.12)](https://glocal.spool.co.jp/news/2026/1223/))
- Whether that vulnerability was used in the intrusion is still being investigated. [Official] ([S-Pool Glocal, notice on unauthorized access to the Kobe booking system (2026.12)](https://glocal.spool.co.jp/news/2026/1223/))
- The intrusion method and vulnerability type are undisclosed. [Official] ([S-Pool Glocal, notice on unauthorized access to the Kobe booking system (2026.12)](https://glocal.spool.co.jp/news/2026/1223/))
- Where we looked: Kobe City press release, S-Pool Glocal notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the cause is known, preserve web and database logs from before the patch and check outbound transfers first.
- **Check after patching:** When patching a flaw, check on the same day whether it had already been used.
- **Subcontractor reporting:** Set a contract deadline for subcontractors to report known flaws up to the city.

## References

- Kobe City, press release on suspension of bulky waste online booking (2026.12.23): https://www.city.kobe.lg.jp/a04164/395371918854.html
- S-Pool Glocal, notice on unauthorized access to the Kobe booking system (2026.12.23): https://glocal.spool.co.jp/news/2026/1223/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
