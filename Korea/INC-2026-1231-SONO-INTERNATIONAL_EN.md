# [Incident Record] Sono International (소노인터내셔널) (Sono Hotels & Resorts guest data)

> Summary: Some guests: names, stay dates, hotel, plate and member numbers; scale undisclosed. Access permission misconfiguration let outsiders view the data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-SONO-INTERNATIONAL |
| Target | Sono International (소노인터내셔널) (Sono Hotels & Resorts guest data) |
| Category | Domestic |
| Occurred | found 12.28 |
| Disclosed | 12.31 |
| Type | Data exposure |
| Damage | Some guests: names, stay dates, hotel, plate and member numbers; scale undisclosed |
| Cause | Access permission misconfiguration let outsiders view the data |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.28: The misconfiguration was found, outside access blocked and settings corrected. [Reported]
- The company says it was not an outside hack. It did not say how long the data was open. [Reported]
- Passwords are not included. It reported to the PIPC. [Reported]

## 2. Attack Techniques

- A wrong permission setting allowed abnormal lookups for some time. Actual lookups are being counted. [Reported] ([Boannews, Sono International customer data leak (2026.12.31)](https://www.boannews.com/news/articleView.html?idxno=148382))
- Where we looked: Boannews, a tracking site. The Yonhap article did not open.

## 3. Prevention Checkpoints

- **Permissions:** At each release, call booking lookups while logged out and confirm they are refused.
- **Exposure window:** Keep setting changes and access logs together so the window can be worked out.

## References

- Boannews, Sono International customer data leak (2026.12.31): https://www.boannews.com/news/articleView.html?idxno=148382

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
