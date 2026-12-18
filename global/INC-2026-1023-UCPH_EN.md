# [Incident Record] University of Copenhagen (Denmark)

> Summary: About 525,000 people (CPR numbers, etc.), about 20,000 access PINs. Unauthorized access to a test environment holding real data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1023-UCPH |
| Target | University of Copenhagen (Denmark) |
| Category | Overseas |
| Occurred | Detected 10.20 |
| Disclosed | 10.23 |
| Type | Data leak |
| Damage | About 525,000 people (CPR numbers, etc.), about 20,000 access PINs |
| Cause | Unauthorized access to a test environment holding real data |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The University of Copenhagen disclosed on October 23 that information on about 525,000 people had been exposed through a breach of a test environment [Official].
- It contained names, civil registration (CPR) numbers, phone numbers, personal emails, and access PINs of about 20,000 staff and students [Official].

## 2. Attack Techniques

- The attack was detected on October 20, and what the hacker accessed was a test environment. [Official] ([Infosecurity Magazine, Copenhagen University Breach Compromises Data on Half a Million People (2026.10)](https://www.infosecurity-magazine.com/news/copenhagen-university-data-breach/))
- The test environment held real personal information and access PINs. [Reported] ([Infosecurity Magazine, Copenhagen University Breach Compromises Data on Half a Million People (2026.10)](https://www.infosecurity-magazine.com/news/copenhagen-university-data-breach/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: Infosecurity Magazine, security media search. [Reported] ([Infosecurity Magazine, Copenhagen University Breach Compromises Data on Half a Million People (2026.10)](https://www.infosecurity-magazine.com/news/copenhagen-university-data-breach/))

## 3. Prevention Checkpoints

- **Test data:** Use pseudonymized data in test environments instead of real data such as CPR numbers and PINs. (based on inferred path)
- **Access PINs:** Change exposed access PINs immediately and store PINs separately from business DBs.

## References

- Infosecurity Magazine, Copenhagen University Breach Compromises Data on Half a Million People (2026.10): https://www.infosecurity-magazine.com/news/copenhagen-university-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
