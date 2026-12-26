# [Incident Record] Densan (Miyazaki IT services, direct debit data transfer, Japan)

> Summary: More than 340,000 records incl. direct debit accounts possibly leaked. Unauthorized access to servers, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-DENSAN-MIYAZAKI |
| Target | Densan (Miyazaki IT services, direct debit data transfer, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.14 |
| Type | Data leak |
| Damage | More than 340,000 records incl. direct debit accounts possibly leaked |
| Cause | Unauthorized access to servers, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Densan, an IT services company in Miyazaki, was breached and more than 340,000 personal records may have leaked, it was reported on December 14. [Reported]
- Department store Miyazaki Yamakataya, which outsources direct debits to it, said on December 17 that bank, branch, account number, account name and debit amounts of 191 customers leaked. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([Miyazaki Yamakataya notice on unauthorized access at contractor Densan (2026.12)](https://www.yamakataya.co.jp/pages/news-miyazaki_20261217))
- Where we looked: Miyazaki Yamakataya notice, NHK (headline); the Densan notice could not be opened.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Companies that outsource debit data should confirm with the vendor, record by record, whether their customers are included.
- **Delete after transfer:** Remove debit files from servers as soon as the bank confirms processing.
- **Warn of refund scams:** Tell customers not to respond to refund callers who seem to know their account and debit amounts.

## References

- Miyazaki Yamakataya notice on unauthorized access at contractor Densan (2026.12.17): https://www.yamakataya.co.jp/pages/news-miyazaki_20261217
- NHK, Densan breached, over 340,000 personal records possibly leaked (2026.12.14): https://news.web.nhk/newsweb/na/nd-20261214de91494

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
