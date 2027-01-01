# [Incident Record] York University (Canada)

> Summary: Data from 14 departmental web forms (from 2007), some ID and medical information. Unauthorized theft of departmental online form data, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-YORK-UNIV |
| Target | York University (Canada) |
| Category | Overseas |
| Occurred | Undisclosed (detected 10.25) |
| Disclosed | 11.9 |
| Type | Data leak |
| Damage | Data from 14 departmental web forms (from 2007), some ID and medical information |
| Cause | Unauthorized theft of departmental online form data, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- York University in Toronto disclosed that personal data was stolen without authorization from online forms of several departments [Official].
- The data is from the sites of 14 departments and faculties including the Schulich School of Business, and includes data as far back as 2007 [Reported].

## 2. Attack Techniques

- It was detected on October 25; the systems were blocked with external experts and it was reported to the police and the Information and Privacy Commissioner of Ontario. [Official] ([SC Media, York University discloses data breach affecting departmental forms (2026.11)](https://www.scworld.com/brief/york-university-discloses-data-breach-affecting-departmental-forms))
- Mainly contact details, dates of birth and academic history were taken; some records include diagnoses, disability status and financial information. [Reported] ([SC Media, York University discloses data breach affecting departmental forms (2026.11)](https://www.scworld.com/brief/york-university-discloses-data-breach-affecting-departmental-forms))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: SC Media (citing CyberInsider), Cyber Management Alliance November roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Survey all web forms run separately by each department and the storage behind them.
- **Retention periods:** Delete personal data whose purpose has ended, such as form submissions from 2007.

## References

- SC Media, York University discloses data breach affecting departmental forms (2026.11.9): https://www.scworld.com/brief/york-university-discloses-data-breach-affecting-departmental-forms

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
