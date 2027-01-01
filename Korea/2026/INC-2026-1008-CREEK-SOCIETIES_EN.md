# [Incident Record] Creek (크릭) (outsourced society membership management; 6+ societies incl. Architectural Institute of Korea)

> Summary: Members' names, IDs, contacts, bank account numbers, etc. at 6+ societies; number of people undisclosed. Hack of the data system of Creek, an outsourced processor managing societies.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1008-CREEK-SOCIETIES |
| Target | Creek (크릭) (outsourced society membership management; 6+ societies incl. Architectural Institute of Korea) |
| Category | Domestic |
| Occurred | 10.7 |
| Disclosed | 10.8 |
| Type | Outsourced processor system breach |
| Damage | Members' names, IDs, contacts, bank account numbers, etc. at 6+ societies; number of people undisclosed |
| Cause | Hack of the data system of Creek, an outsourced processor managing societies |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.7: Abnormal access by external hacking was confirmed. [Reported]
- 10.8: The Architectural Institute of Korea (대한건축학회), the Korean Institute of Power Electronics (전력전자학회), the Urban Design Institute of Korea (한국도시설계학회), the Korean Society for Noise and Vibration Engineering (한국소음진동공학회), the Korean Institute of Interior Design (한국실내디자인학회) and the Korean Magnetics Society (한국자기학회) posted apologies on their websites; five of them used the same format. [Reported]
- 10.8: Leaked items were name, ID, date of birth, email, mobile phone, bank account number, postal address and one-way encrypted password; they said resident registration numbers were not collected. [Reported]
- 10.11: The Korean Institute of Interior Design said the data system of Creek, its outsourced management processor, was the target. The Korea Institute of Construction Engineering and Management (한국건설관리학회) and the Korea Institute for Structural Maintenance and Inspection (한국구조물진단유지관리공학회) also posted notices with the same title on the same day, but a link to the outsourced processor was not confirmed in reports. [Reported]

### Downstream/chain impact and follow-up notices

- 10.8: The Korean Institute of Power Electronics also posted an apology for the leak of members' personal data on its website. [Reported]
- 10.8: The Urban Design Institute of Korea also posted an apology for the leak of members' personal data on its website. [Reported]
- 10.8: The Korean Society for Noise and Vibration Engineering also posted an apology notice for the leak of members' personal data caused by the hack of the same outsourced processor's system. [Reported]
- 10.8: The Korean Magnetics Society also posted an apology notice for the leak of members' personal data caused by the hack of the same outsourced processor's system. [Reported]

## 2. Attack Techniques

- The target was the data system of Creek, the outsourced processor handling membership management for several societies; how Creek was breached was not disclosed. [Reported] ([Special Times (스페셜타임스), Report on leak of members' personal data at 6 societies (title unconfirmed) (2026.10.11)](https://www.specialtimes.co.kr/news/articleView.html?idxno=472714))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: 4 web searches (society leak, Creek, Construction Engineering and Management institute); Special Times report

## 3. Prevention Checkpoints

- **Cause undisclosed:** Membership-management outsourced processors like Creek should separate data per society and apply two-factor authentication and source IP restrictions to admin accounts.
- **Cause undisclosed:** Client societies should reset member passwords and reconsider the need to keep bank account numbers, to reduce exfiltration damage.

## References

- Special Times, Report on leak of members' personal data at 6 societies (title unconfirmed) (2026.10.11): https://www.specialtimes.co.kr/news/articleView.html?idxno=472714

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
