# [Incident Record] Odido (Netherlands)

> Summary: Identity data, account numbers, passport and license numbers of 6.2 million people. Unauthorized access to the customer contact system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0212-ODIDO |
| Target | Odido (Netherlands) |
| Category | Overseas |
| Occurred | 2.7 |
| Disclosed | 2.12 |
| Type | Data leak |
| Damage | Identity data, account numbers, passport and license numbers of 6.2 million people |
| Cause | Unauthorized access to the customer contact system; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The customer contact system of Odido, the largest mobile carrier in the Netherlands, was breached, and data of about 6.2 million current and former customers went out [Official]. It is an ID-document-grade data leak, including even passport and driver's license numbers and account numbers [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The company said there was unauthorized access to the customer contact system on February 7–8. [Reported] ([SecurityWeek, Dutch Carrier Odido Discloses Data Breach Impacting 6 Million (2026.2)](https://www.securityweek.com/dutch-carrier-odido-discloses-data-breach-impacting-6-million/amp/))
- Names, addresses, phone numbers, emails, dates of birth, customer numbers, account numbers, and passport and driver's license numbers with expiry dates were leaked. [Official] ([SecurityWeek, Dutch Carrier Odido Discloses Data Breach Impacting 6 Million (2026.2)](https://www.securityweek.com/dutch-carrier-odido-discloses-data-breach-impacting-6-million/amp/))
- It said passwords, call records and billing data were not leaked and core telecom services did not stop. [Official] ([Kaseya, The Week in Breach News 02/18/26 (2026.2)](https://www.kaseya.com/blog/the-week-in-breach-news-02-18-26/))
- Later it was reported that ShinyHunters published the data and threatened to release 1 million records a day. [Reported] ([SOCRadar, Major Cyber Attacks of February 2026 (2026.3)](https://socradar.io/blog/major-cyber-attacks-february-2026/))
- Where we looked: SecurityWeek (citing the company notice), Kaseya weekly roundup, SOCRadar February roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external access paths to customer service and CRM systems and agent account authentication.
- **Minimal exposure:** Mask identification numbers such as passport and license numbers on customer service screens by default and detect bulk queries.

## References

- SecurityWeek, Dutch Carrier Odido Discloses Data Breach Impacting 6 Million (2026.2): https://www.securityweek.com/dutch-carrier-odido-discloses-data-breach-impacting-6-million/amp/
- Kaseya, The Week in Breach News 02/18/26 (2026.2): https://www.kaseya.com/blog/the-week-in-breach-news-02-18-26/
- SOCRadar, Major Cyber Attacks of February 2026 (2026.3): https://socradar.io/blog/major-cyber-attacks-february-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
