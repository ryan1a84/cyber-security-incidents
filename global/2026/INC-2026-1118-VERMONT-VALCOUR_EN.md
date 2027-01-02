# [Incident Record] Vermont police records system Valcour (vendor CrossWind, USA)

> Summary: Large volume of statewide police call records, names, birth dates, license numbers believed stolen; system abandoned. Police records vendor breached; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1118-VERMONT-VALCOUR |
| Target | Vermont police records system Valcour (vendor CrossWind, USA) |
| Category | Overseas |
| Occurred | 11.11–11.12 |
| Disclosed | 11.18 |
| Type | Supply chain |
| Damage | Large volume of statewide police call records, names, birth dates, license numbers believed stolen; system abandoned |
| Cause | Police records vendor breached; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 11.11–11.12: An intruder got in and copied data. The vendor noticed on 11.16. [Reported]
- 11.17: The state took the system offline and disclosed a potential security incident. The FBI is investigating. [Reported]
- Early December: The state gave up on restoring it. About 53 agencies use a stopgap system. [Reported]
- 12.31: The state and vendor said a large amount of data is believed copied. No ransom was demanded. [Reported]

## 2. Attack Techniques

- The method is undisclosed. There is no evidence the state's own systems were entered. [Reported] ([Cybersixt, Vermont police data breach: Valcour records believed stolen (2026.12.31)](https://cybersixt.com/originals/vermont-valcour-data-theft))
- Where we looked: WCAX, Cybersixt, Boston Globe (headline).

## 3. Prevention Checkpoints

- **Vendor dependence:** Keep a read-only copy so dispatch and records work when the vendor is down.
- **Notice period:** Write the vendor's notice period in hours, not days.

## References

- WCAX, Vermont police records stolen in cyberattack (2026.12.31): https://www.wcax.com/2026/12/31/vermont-police-records-stolen-cyberattack/
- Cybersixt, Vermont police data breach: Valcour records believed stolen (2026.12.31): https://cybersixt.com/originals/vermont-valcour-data-theft

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
