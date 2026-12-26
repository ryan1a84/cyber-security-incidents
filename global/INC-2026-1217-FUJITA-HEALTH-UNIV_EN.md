# [Incident Record] Fujita Health University (university and hospital, Japan)

> Summary: 13,000 patients and 30,000 staff confirmed; 20,000 students and family possible. Unauthorized access to 7 systems incl. REDCap, path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-FUJITA-HEALTH-UNIV |
| Target | Fujita Health University (university and hospital, Japan) |
| Category | Overseas |
| Occurred | 12.13 |
| Disclosed | 12.17 |
| Type | Data leak |
| Damage | 13,000 patients and 30,000 staff confirmed; 20,000 students and family possible |
| Cause | Unauthorized access to 7 systems incl. REDCap, path under investigation |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The university first announced a possible leak from its student system on December 17, then said on December 24 that seven systems, including academic, research data and staff systems, were affected. [Official]
- Leaks were confirmed for about 13,000 patients and research subjects (names and birth dates) and about 30,000 current and former staff. Data on about 20,000 students and family members, including grades, health status and bank details, may also have leaked. [Official]
- It includes images of driver's licenses, insurance cards and My Number cards collected for consent in a vaccine study. [Official]

## 2. Attack Techniques

- The intrusion took place on December 13, and third-party operations were found in the REDCap research data system on December 14. [Official] ([Fujita Health University notice (REDCap etc., first report) (2026.12)](https://www.fujita-hu.ac.jp/admission/vsfo8q000002ngnr.html))
- The intrusion method and vulnerability type are undisclosed. [Official] ([Fujita Health University notice (REDCap etc., first report) (2026.12)](https://www.fujita-hu.ac.jp/admission/vsfo8q000002ngnr.html))
- Where we looked: Fujita Health University notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** When one system is breached, stop and check every system reachable with the same accounts.
- **Separate research data:** Keep only study IDs in research databases and store the key table elsewhere.
- **Delete ID images:** Delete ID images used for consent as soon as verification is done.

## References

- Fujita Health University notice (REDCap etc., first report) (2026.12.24): https://www.fujita-hu.ac.jp/admission/vsfo8q000002ngnr.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
