# [Incident Record] Seoul National University of Science and Technology (서울과학기술대학교) (staff integrated information system)

> Summary: Resident registration numbers, account numbers and academic records of 996 students. Staff integrated information system hacked; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-SEOULTECH |
| Target | Seoul National University of Science and Technology (staff integrated information system) |
| Category | Domestic |
| Occurred | 12.4 |
| Disclosed | 12.10 |
| Type | Business system hack |
| Damage | Resident registration numbers, account numbers and academic records of 996 students |
| Cause | Staff integrated information system hacked; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-17 |

## 1. Incident Overview

- 12.4: The staff integrated information system was hacked and student data was leaked. [Reported]
- 12.10: It was reported that 996 students' resident registration numbers, student numbers, addresses, phone numbers, emails and account numbers, as well as department, grades, scholarship history, academic advisor and admission track name, were leaked. [Reported]
- 12.10: The university said it blocked the attacker's IP and related accounts, reported to the Ministry of Education and the PIPC, and is reviewing additional cases. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. There is only the explanation that the staff integrated information system was hacked. [Reported] ([Newspim (뉴스핌), SeoulTech leaks personal data of 996 students… "from student numbers to account numbers" (2026.12.10)](https://www.newspim.com/news/view/20261210001198))
- Since the measures include "blocking related accounts", a staff account may have been used, but this is not a path the university disclosed. [Inferred] ([Newspim, same article (2026.12.10)](https://www.newspim.com/news/view/20261210001198))
- Where we looked: Newspim report, Dailysecu breaking news list, web search (SeoulTech integrated information system hack 996 people).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Apply multi-factor authentication and access IP restrictions to external access to the staff integrated information system.
- **Academic data:** Mask resident registration numbers and account numbers by default on staff screens, and alert on bulk queries/downloads.

## References

- Newspim, SeoulTech leaks personal data of 996 students… "from student numbers to account numbers" (2026.12.10): https://www.newspim.com/news/view/20261210001198

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
