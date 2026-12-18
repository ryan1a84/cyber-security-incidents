# [Incident Record] Trenitalia (Italy)

> Summary: Notification of leaked customer identity, ID document and travel data. Detected in October 2025, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0626-TRENITALIA |
| Target | Trenitalia (Italy) |
| Category | Overseas |
| Occurred | 2025.10 |
| Disclosed | 6.26 |
| Type | Data leak |
| Damage | Customers' ID document data, dates of birth and travel data; scale undisclosed |
| Cause | Illegal access, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On June 26, Italian state railway operator Trenitalia notified potentially affected customers of a personal data leak by email [Reported].
- The breach was reported to have been first detected in October 2025; identifying affected customers took nearly 8 months [Reported].
- It reported to the data protection authority (Garante) and the national CSIRT and filed a complaint with Rome prosecutors [Reported].

## 2. Attack Techniques

- Leaked items are names, dates of birth, addresses, emails, phone numbers, travel data, loyalty card numbers, occupation data and ID document data. Payment data and login accounts were said to be excluded. [Reported] ([Business Travel News Europe, Trenitalia cyber attack exposes sensitive customer data (2026.6)](https://www.businesstravelnewseurope.com/Ground-Transport/Trenitalia-cyber-attack-exposes-sensitive-customer-data))
- The company explained that "only after completing extensive technical and security analysis could it identify and notify affected customers." [Reported] ([Business Travel News Europe, Trenitalia cyber attack exposes sensitive customer data (2026.6)](https://www.businesstravelnewseurope.com/Ground-Transport/Trenitalia-cyber-attack-exposes-sensitive-customer-data))
- There are reports that the data may have been on the dark web for months. The group responsible has not been identified. [Reported] ([Business Travel News Europe, Trenitalia cyber attack exposes sensitive customer data (2026.6)](https://www.businesstravelnewseurope.com/Ground-Transport/Trenitalia-cyber-attack-exposes-sensitive-customer-data))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Business Travel News Europe, Data Breaches Digest June list.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking external paths that reach the reservation and member DBs and outsourced operations accounts.
- **Confirming the scope of impact:** It took 8 months from detection to notification. Keeping customer DB query logs in advance makes it faster to identify affected people.

## References

- Business Travel News Europe, Trenitalia cyber attack exposes sensitive customer data (2026.6.30): https://www.businesstravelnewseurope.com/Ground-Transport/Trenitalia-cyber-attack-exposes-sensitive-customer-data

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
