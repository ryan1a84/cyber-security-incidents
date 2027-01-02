# [Incident Record] Workout Everything (운동의모든것) (fitness contests and shop)

> Summary: Members' and buyers' names, contacts, addresses, hashed passwords; fake payment page shown; scale undisclosed. Website entered and malware planted.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-UNMO |
| Target | Workout Everything (운동의모든것) (fitness contests and shop) |
| Category | Domestic |
| Occurred | 11.23 |
| Disclosed | 12.31 |
| Type | Malware infection |
| Damage | Members' and buyers' names, contacts, addresses, hashed passwords; fake payment page shown; scale undisclosed |
| Cause | Website entered and malware planted |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Distribution integrity (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 11.23 or so: The website was breached and malware was inserted. [Reported]
- 11.23–12.28: Some mobile buyers were sent to an abnormal payment page. [Reported]
- 12.30: It was found during a check. A notice went up on 12.31. [Reported]

## 2. Attack Techniques

- Malware in the checkout flow opened a different payment page. The initial entry is undisclosed. [Reported] ([Boannews, a run of breach notices on the last day of the year (2026.12.31)](https://www.boannews.com/news/articleView.html?idxno=148384))
- Where we looked: Boannews, a tracking site. The company notice did not open.

## 3. Prevention Checkpoints

- **Payment page:** Compare scripts daily and load only addresses allowed by CSP. (based on inferred path)
- **Card users:** If you paid by mobile in this period, check statements and ask for a new card.

## References

- Boannews, a run of breach notices on the last day of the year (2026.12.31): https://www.boannews.com/news/articleView.html?idxno=148384
- today-leaked, summary citing the company notice (2026.12.31): https://today-leaked.web.app/breach/unmo-2026-12/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
