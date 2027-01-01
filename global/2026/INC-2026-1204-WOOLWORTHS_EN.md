# [Incident Record] Woolworths (retail, Australia)

> Summary: Access to a DB with data on about 14 million customers (actual scale being confirmed). Unauthorized access to customer DB; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-WOOLWORTHS |
| Target | Woolworths (retail, Australia) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.4 |
| Type | Data leak |
| Damage | Access to a DB with data on about 14 million customers (actual scale being confirmed) |
| Cause | Unauthorized access to customer DB; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On Friday, December 4, the company disclosed unauthorized access to a customer DB. The DB holds data on about 14 million Australian customers, and the actual number affected is being confirmed [Official].
- It contains names, dates of birth, addresses, emails, phone numbers and Everyday Rewards card numbers, and the company said it does not include payment cards, bank accounts, passwords or ID documents [Official].
- To protect points, the Everyday Rewards app and web were taken down and the DB was taken offline. In-store and online sales operated normally [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([BankInfoSecurity, Woolworths Hack Puts 14 Million Customer Records at Risk (2026.12.4)](https://www.bankinfosecurity.com/woolworths-hack-puts-14-million-customer-records-at-risk-a-33612))
- Users posted about Everyday Rewards app outages from two days before the official announcement. [Reported] ([BankInfoSecurity, Woolworths Hack Puts 14 Million Customer Records at Risk (2026.12.4)](https://www.bankinfosecurity.com/woolworths-hack-puts-14-million-customer-records-at-risk-a-33612))
- The attacker has not been identified. [Reported] ([BankInfoSecurity, Woolworths Hack Puts 14 Million Customer Records at Risk (2026.12.4)](https://www.bankinfosecurity.com/woolworths-hack-puts-14-million-customer-records-at-risk-a-33612))
- Where we looked: BankInfoSecurity report on the Woolworths announcement.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing access records of apps, APIs and internal accounts connected to the member DB.
- **Points accounts:** Set anomaly detection to catch bulk lookups and points transfers.

## References

- BankInfoSecurity, Woolworths Hack Puts 14 Million Customer Records at Risk (2026.12.4): https://www.bankinfosecurity.com/woolworths-hack-puts-14-million-customer-records-at-risk-a-33612

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
