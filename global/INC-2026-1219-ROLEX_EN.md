# [Incident Record] Rolex (watchmaker, customer data, Switzerland)

> Summary: Customers in several countries; Hong Kong about 157,000, incl. IDs. Unauthorized access to the Azure cloud hosting its applications.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1219-ROLEX |
| Target | Rolex (watchmaker, customer data, Switzerland) |
| Category | Overseas |
| Occurred | detected early December |
| Disclosed | 12.19 |
| Type | Data leak |
| Damage | Customers in several countries; Hong Kong about 157,000, incl. IDs |
| Cause | Unauthorized access to the Azure cloud hosting its applications |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Swiss watchmaker Rolex found unauthorized access to its systems in early December and notified customers in several countries around Dec 18-19. [Reported]
- Hong Kong's privacy watchdog said about 157,050 people may be affected there alone, with Hong Kong ID and passport numbers, financial information, birth dates and employment details. [Reported]
- Compromised credentials and digital keys were replaced and no misuse has been seen. The global total is undisclosed. [Reported]

## 2. Attack Techniques

- An intruder accessed the Microsoft Azure cloud system hosting Rolex applications. [Reported] ([The Nation Thailand, Data breach at Rolex Hong Kong may affect 157,050 people (2026.12)](https://www.nationthailand.com/news/world/40075013))
- That the company replaced compromised credentials and keys suggests accounts or keys were used. [Inferred] ([The Nation Thailand, Data breach at Rolex Hong Kong may affect 157,050 people (2026.12)](https://www.nationthailand.com/news/world/40075013))
- Where we looked: The Nation, Le Temps, BornCity.

## 3. Prevention Checkpoints

- **Cloud key hygiene:** Give cloud service keys expiry dates and block their use from unusual locations automatically. (based on inferred path)
- **ID data retention:** Delete ID numbers and copies once checked; if they must stay, encrypt them apart from other customer data.
- **Delete old data:** Set a retention limit and automatically delete records of closed accounts and ended contracts.

## References

- The Nation Thailand, Data breach at Rolex Hong Kong may affect 157,050 people (2026.12.24): https://www.nationthailand.com/news/world/40075013
- Le Temps, Rolex, the latest victim of an unprecedented wave of data theft sweeping Switzerland (2026.12.19): https://www.letemps.ch/en/articles/rolex-the-latest-victim-of-an-unprecedented-wave-of-data-theft-sweeping-switzerland

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
