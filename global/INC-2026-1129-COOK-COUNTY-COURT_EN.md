# [Incident Record] Cook County Circuit Court (e-filing and case records, Illinois, US)

> Summary: E-filing and case lookup down, paper filing until 12.18, no sign of data theft. Ransomware, entry path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1129-COOK-COUNTY-COURT |
| Target | Cook County Circuit Court (e-filing and case records, Illinois, US) |
| Category | Overseas |
| Occurred | 11.26 |
| Disclosed | 11.29 |
| Type | Ransomware |
| Damage | E-filing and case lookup down, paper filing until 12.18, no sign of data theft |
| Cause | Ransomware, entry path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- 11.26: The court portal and case management system (Odyssey) went down on Thanksgiving. The court announced the outage on 11.29. [Reported]
- From 11.30, filings had to be made on paper in person. Hearings went ahead as scheduled. [Reported]
- 12.18: E-filing and the portal reopened. Officials saw no sign of personal data theft. [Reported]

## 2. Attack Techniques

- The clerk said the FBI determined it was ransomware. The entry method and group are undisclosed. [Reported] ([WTTW, Cyberattack Impacting Cook County Court System Was 'Ransomware Issue,' Clerk Says (2026.12.01)](https://news.wttw.com/node/55523))
- Where we looked: WTTW, The Record.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check internet-facing servers and admin accounts before holidays.
- **Continuity:** Set paper procedures and deadline extensions in advance for e-filing outages.

## References

- WTTW, Cyberattack Impacting Cook County Court System Was 'Ransomware Issue,' Clerk Says (2026.12.01): https://news.wttw.com/node/55523
- WTTW, Cook County Court's Critical E-Filing, Records Services Restored (2026.12.18): https://news.wttw.com/node/55654

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
