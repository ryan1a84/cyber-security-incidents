# [Incident Record] Minkabu The Infonoid (FX and futures information service for financial firms, Japan)

> Summary: About 280,000 IDs and passwords, 2,300 names, 120 emails. Unauthorized access to the login DB server; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-MINKABU-SOLUTION |
| Target | Minkabu The Infonoid (FX and futures information service for financial firms, Japan) |
| Category | Overseas |
| Occurred | Found 12.21 |
| Disclosed | 12.28 |
| Type | Data leak |
| Damage | About 280,000 IDs and passwords, 2,300 names, 120 emails |
| Cause | Unauthorized access to the login DB server; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.21: Unauthorized access was found and stored data had been viewed. It was reported on 12.25 and disclosed on 12.28. [Reported]
- The service is view-only, so the data cannot be used to trade or transfer money. [Reported]
- It involves a different system from the November media service case. See INC-2026-1127-MINKABU-MEDIA. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([PRSOL:CC, Minkabu leaks 280,000 IDs and passwords (2026.12.28)](https://www.prsol.cc/2026/12/28/minkabu-solution-breach-280k-credentials-analysis/))
- Where we looked: PRSOL:CC. The company filing did not open.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Keep the login DB on its own server and allow only checks from the web server.
- **Investors:** Change brokerage accounts that share the password first.

## References

- PRSOL:CC, Minkabu leaks 280,000 IDs and passwords (2026.12.28): https://www.prsol.cc/2026/12/28/minkabu-solution-breach-280k-credentials-analysis/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
