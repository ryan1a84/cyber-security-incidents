# [Incident Record] Florida Department of Education (Financial Aid Portal) (USA)

> Summary: Up to about 4.9 million people (including SSNs). Unauthorized access to the financial aid portal; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1029-FLDOE-FINAID |
| Target | Florida Department of Education (Financial Aid Portal) (USA) |
| Category | Overseas |
| Occurred | Early October (detected 10.19) |
| Disclosed | 10.29 |
| Type | Data leak |
| Damage | Up to about 4.9 million people (including SSNs) |
| Cause | Unauthorized access to the financial aid portal; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Florida Department of Education (FLDOE) confirmed criminal unauthorized access to its financial aid website [Official].
- About 4.9 million people may be affected, and leaked items include SSNs, dates of birth and addresses [Official]. It said scholarship and disbursement operations were not affected.

## 2. Attack Techniques

- Hackers accessed the financial aid website in early October, and the department learned of it on October 19. [Reported] ([CBS Miami, Hackers breached Florida's Department of Education financial aid website, officials confirm (2026.10)](https://www.cbsnews.com/miami/news/florida-department-of-education-financial-aid-website-data-breach-october-2026/))
- The department put the number of affected people at about 4.9 million and said leaked items may differ by person. [Official] ([SecurityWeek, Florida Student Aid Website Hack Puts Data of 4.9 Million People at Risk (2026.11)](https://www.securityweek.com/florida-student-aid-website-hack-puts-data-of-4-9-million-people-at-risk/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: SecurityWeek, CBS Miami, security media searches. [Reported] ([SecurityWeek, Florida Student Aid Website Hack Puts Data of 4.9 Million People at Risk (2026.11)](https://www.securityweek.com/florida-student-aid-website-hack-puts-data-of-4-9-million-people-at-risk/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the financial aid portal's externally exposed pages and APIs and admin accounts.
- **Retained data:** Set a retention period for old applicants' SSNs and delete them or store them separately.

## References

- CBS Miami, Hackers breached Florida's Department of Education financial aid website, officials confirm (2026.10.29): https://www.cbsnews.com/miami/news/florida-department-of-education-financial-aid-website-data-breach-october-2026/
- SecurityWeek, Florida Student Aid Website Hack Puts Data of 4.9 Million People at Risk (2026.11.2): https://www.securityweek.com/florida-student-aid-website-hack-puts-data-of-4-9-million-people-at-risk/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
