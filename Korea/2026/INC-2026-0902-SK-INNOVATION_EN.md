# [Incident Record] SK Innovation (SK이노베이션) (Internal Business System)

> Summary: Employee names, departments, titles, contact details and internal emails; scale undisclosed. Abnormal external access to the internal user information page of an internal business system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0902-SK-INNOVATION |
| Target | SK Innovation (Internal Business System) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 9.2 |
| Type | Internal system compromise |
| Damage | Employee names, departments, titles, contact details and internal emails; scale undisclosed |
| Cause | Abnormal external access to the internal user information page of an internal business system |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 9.2: It was reported that abnormal external access was found on the internal user information page of an internal business system, leaking employee names, departments, titles, contact details and internal emails. The company said resident registration numbers and financial information were not leaked. [Reported]
- 9.2: The company blocked external access to the system and reported to KISA and others. [Reported]
- 9.5: A report said that during the same period (8.27–9.1) internal business systems were attacked together with Lotte Chemical's, and that the intrusion path was under investigation. [Reported]

## 2. Attack Techniques

- Abnormal access from outside was made to the internal user information page within the internal business system; the specific path was not disclosed. [Reported] ([BusinessPost (비즈니스포스트), Signs confirmed that SK Innovation and Lotte Chemical were hacked (2026.9.2)](https://www.businesspost.co.kr/BP?command=article_view&num=446196))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: BusinessPost; Boannews (보안뉴스) column; web search

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review the authentication segment of internal business systems reachable from outside and the access permissions of employee information lookup pages. (based on inferred path)
- **Cause undisclosed:** Detect and limit bulk lookups on the employee information page to reduce the scope of a leak.

## References

- BusinessPost, Signs confirmed that SK Innovation and Lotte Chemical were hacked, "No secondary damage so far" (2026.9.2): https://www.businesspost.co.kr/BP?command=article_view&num=446196
- Boannews, [Bae Jong-chan's Security Big Data] Large-company employee personal information wide open to hacking (2026.9.5): https://www.boannews.com/news/articleView.html?idxno=145665

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
