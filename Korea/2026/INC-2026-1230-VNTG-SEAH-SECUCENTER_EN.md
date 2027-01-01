# [Incident Record] VNTG (브이엔티지) (SeAH Group security portal Secu Center)

> Summary: SeAH Group staff and leavers: names, departments, emails, phishing drill results; scale undisclosed. Credentials issued by an exposed development server also worked in production.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1230-VNTG-SEAH-SECUCENTER |
| Target | VNTG (브이엔티지) (SeAH Group security portal Secu Center) |
| Category | Domestic |
| Occurred | 12.24–12.25 |
| Disclosed | 12.30 |
| Type | Access key abuse |
| Damage | SeAH Group staff and leavers: names, departments, emails, phishing drill results; scale undisclosed |
| Cause | Credentials issued by an exposed development server also worked in production |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.24 18:37–12.25 09:21: The attacker looked up and took staff data. [Reported]
- 12.28 14:00: The breach was found while investigating a detected outside attack. [Reported]
- Leavers also lost PC IP addresses, last login times and USB records. [Reported]
- 12.30: The company posted a notice and reported to KISA and the PIPC. [Reported]

## 2. Attack Techniques

- Credentials issued by an internet-facing development server were used on the production server to gain admin rights. [Reported] ([DailySecu, SeAH Group security portal hacked (2026.12.31)](https://www.dailysecu.com/news/articleView.html?idxno=210633))
- Where we looked: DailySecu. The company notice was not found.

## 3. Prevention Checkpoints

- **Separate dev and prod:** Use different signing keys and passwords per environment, and test that a dev token is refused in production.
- **Development servers:** Find internet-facing dev and test servers and move them behind a VPN.
- **Drill results:** Lists of staff who failed phishing drills are target lists; store them without names.

## References

- DailySecu, SeAH Group security portal hacked (2026.12.31): https://www.dailysecu.com/news/articleView.html?idxno=210633

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
