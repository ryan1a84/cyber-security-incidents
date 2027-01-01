# [Incident Record] Minnesota Department of Revenue (website contact forms, USA)

> Summary: About 20,000 people: names and emails; of these 1,200 tax IDs and 300 Social Security numbers. Possible unauthorized access to the website admin area; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-MINNESOTA-REVENUE |
| Target | Minnesota Department of Revenue (website contact forms, USA) |
| Category | Overseas |
| Occurred | detected 12.15 |
| Disclosed | 12.29 |
| Type | Data leak |
| Damage | About 20,000 people: names and emails; of these 1,200 tax IDs and 300 Social Security numbers |
| Cause | Possible unauthorized access to the website admin area; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.15: Possible unauthorized access to the website admin area was found. [Reported]
- 12.29: It was announced. Tax IDs that people typed into contact forms were still stored. [Reported]
- Other state systems were not compromised, the state said. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Yahoo News, MN Department of Revenue data breach (2026.12.29)](https://www.yahoo.com/news/us/articles/mn-department-revenue-data-breach-182500143.html))
- Where we looked: Yahoo News (local broadcast story).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Move the CMS admin page behind a VPN and turn on MFA.
- **Contact forms:** Block ID-like numbers at input and delete handled inquiries automatically.

## References

- Yahoo News, MN Department of Revenue data breach (2026.12.29): https://www.yahoo.com/news/us/articles/mn-department-revenue-data-breach-182500143.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
