# [Incident Record] CDS Superstores (The Range, Wilko, Homebase; retail, UK)

> Summary: Online customers' names, contacts, addresses, some card expiry dates. Temporary unauthorized access to its systems, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-CDS-SUPERSTORES |
| Target | CDS Superstores (The Range, Wilko, Homebase; retail, UK) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.15 |
| Type | Data leak |
| Damage | Online customers' names, contacts, addresses, some card expiry dates |
| Cause | Temporary unauthorized access to its systems, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- CDS Superstores, owner of The Range, Wilko and Homebase, told customers on Dec 15 that their data had been accessed. [Reported]
- Names, emails, phones and delivery addresses are involved; for The Range also billing addresses, cardholder name, expiry date and masked card number. Full numbers and CVVs are not. [Reported]
- Systems were shut down, access blocked and the ICO notified. No count was given. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([ITV News, The Range, Wilko and Homebase customer data accessed in cyberattack (2026.12)](https://www.itv.com/news/2026-12-15/the-range-wilko-and-homebase-customer-data-accessed-in-cyberattack))
- Where we looked: ITV News, Hackread.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, start with alerts on bulk queries and downloads from customer databases and reissue of external accounts and sessions.
- **Separate brand databases:** When one system runs several brands, split database accounts and rights by brand so all customers cannot be queried at once.
- **Phishing notice:** Tell affected customers which fields leaked and where to report suspicious contacts.

## References

- ITV News, The Range, Wilko and Homebase customer data accessed in cyberattack (2026.12.15): https://www.itv.com/news/2026-12-15/the-range-wilko-and-homebase-customer-data-accessed-in-cyberattack
- Hackread, Top UK Brands The Range, Gumtree, Travelodge and Sainsbury's Disclose Breaches (2026.12.16): https://hackread.com/uk-brands-range-travelodge-gumtree-sainsburys-breaches/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
