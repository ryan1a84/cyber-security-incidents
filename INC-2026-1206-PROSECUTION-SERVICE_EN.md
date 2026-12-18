# [Incident Record] Prosecution Service (공소청) (Employee Welfare Site)

> Summary: 13,927 employees. External access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1206-PROSECUTION-SERVICE |
| Target | Prosecution Service (Employee Welfare Site) |
| Category | Domestic |
| Occurred | 12.4 |
| Disclosed | 12.6 |
| Type | Web service intrusion |
| Damage | 13,927 employees |
| Cause | External access; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- In Section 3.8 of the report, this is grouped under the item 'Prosecution Service, Great Books (그레이트북스), T'order (티오더)'. All three disclosed only external unauthorized access and did not reveal the path [Official]. For T'order, the leaked items include store owners' store account IDs and passwords, so owners who use the same password on other services face a risk of further damage [Inferred].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailian (데일리안) (2026.12.7): states only 'abnormal external access'; site name Welfare Stepping Stones (복지징검다리), separate from the investigation network; Foxcg (폭스씨지) roundup article (2026.12.11): intrusion circumstances under investigation, outsourced operator not named; search: 'Prosecution Service employee welfare site personal information leak hacking', 'Welfare Stepping Stones hacking leak outsourced vendor'; search: Prosecution Service Welfare Stepping Stones personal information leak cause National Assembly audit, lawmakers, investigation; search: Welfare Stepping Stones hacking; search: Prosecution Service employee personal information leak welfare site outsourced vendor hacking circumstances

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external access paths and admin accounts of the employee welfare site (Welfare Stepping Stones).
- **Employee information lookup:** Apply identity verification to the welfare site's employee information lookup function. (based on inferred path)

## References

- Dailysecu (데일리시큐), Prosecution Service employee welfare site leak (2026.12.6): https://www.dailysecu.com/news/articleView.html?idxno=210010

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
