# [Incident Record] Baylor Scott & White Health (hospital group, Texas, USA)

> Summary: About 8.78 million people: names, birth dates, contacts; for some, Social Security numbers. Unauthorized access to some systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-BAYLOR-SCOTT-WHITE |
| Target | Baylor Scott & White Health (hospital group, Texas, USA) |
| Category | Overseas |
| Occurred | 11.7–11.11 |
| Disclosed | 12.29 |
| Type | Data leak |
| Damage | About 8.78 million people: names, birth dates, contacts; for some, Social Security numbers |
| Cause | Unauthorized access to some systems; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 11.7–11.11: An intruder obtained personal data. The breach was found around 11.11. [Reported]
- 12.29: Letters began going out. A Texas filing of 12.30 lists 8,775,696 people. [Reported]
- About 7.97 million are Texans. Health records were unaffected, it said. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Bitdefender, Data breach at Baylor Scott & White (2026.12.31)](https://www.bitdefender.com/en-us/blog/hotforsecurity/baylor-scott-white-data-breach))
- Where we looked: Bitdefender, FOX 4. The WFAA article did not open.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Find how many Social Security numbers sit in admin and billing databases outside health records.
- **Detection:** Alert on outbound volume per server to catch multi-day exfiltration.

## References

- Bitdefender, Data breach at Baylor Scott & White (2026.12.31): https://www.bitdefender.com/en-us/blog/hotforsecurity/baylor-scott-white-data-breach
- FOX 4, Baylor Scott & White data breach (2026.12.31): https://www.fox4news.com/news/baylor-scott-white-data-breach-exposes-personal-info-nearly-8-million-texans

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
