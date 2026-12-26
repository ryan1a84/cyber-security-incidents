# [Incident Record] United Arrows (apparel online store, Japan)

> Summary: About 5.42 million customers, incl. partial card numbers, purchase history. Access limits on store management system bypassed, method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-UNITED-ARROWS |
| Target | United Arrows (apparel online store, Japan) |
| Category | Overseas |
| Occurred | 12.5-12.6 |
| Disclosed | 12.07 |
| Type | Data leak |
| Damage | About 5.42 million customers, incl. partial card numbers, purchase history |
| Cause | Access limits on store management system bypassed, method undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- United Arrows first announced on December 7 that its online store management and analytics system had been accessed on December 5 and 6 and data taken out. Its second report on December 22 put the number at about 5.42 million people. [Official]
- About 1.31 million were in the management system only, 2.75 million in the analytics system only and 1.36 million in both. The data covers names, addresses, phone numbers, emails, hashed passwords, cardholder name, expiry date, first six and last two card digits, and browsing and purchase history. [Official]
- The store and app run on a separate system and remain open. The company has reported to the privacy regulator and consulted the police. [Official]

## 2. Attack Techniques

- A third party got around access restrictions by illicit means. The company closed the route by blocking traffic, limiting connection sources and revoking related credentials. [Official] ([United Arrows, second report on personal data leak from unauthorized access (2026.12)](https://www.united-arrows.co.jp/news/16762/))
- The intrusion method and vulnerability type are undisclosed. [Official] ([United Arrows, second report on personal data leak from unauthorized access (2026.12)](https://www.united-arrows.co.jp/news/16762/))
- Where we looked: United Arrows second report, ITmedia.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Even before the bypass is explained, allow access to management and analytics systems only from approved sources with multi-factor authentication.
- **Analytics data:** Pseudonymize member IDs in analytics so purchase history does not link straight to a person.
- **Withdrawn members:** Move transaction records kept for legal reasons out of the live system.

## References

- United Arrows, second report on personal data leak from unauthorized access (2026.12.22): https://www.united-arrows.co.jp/news/16762/
- ITmedia, United Arrows leaks data of about 5.42 million people (2026.12.23): https://www.itmedia.co.jp/news/article/2612/23/2000004320/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
