# [Incident Record] The Prop (더프롭) (film and drama prop rental)

> Summary: Customer names, production titles, phones and rentals; staff attendance and rosters; scale undisclosed. Weak security settings in the rental management system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1227-THEPROP |
| Target | The Prop (더프롭) (film and drama prop rental) |
| Category | Domestic |
| Occurred | 12.21 |
| Disclosed | 12.27 |
| Type | Security misconfiguration |
| Damage | Customer names, production titles, phones and rentals; staff attendance and rosters; scale undisclosed |
| Cause | Weak security settings in the rental management system |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.21 23:53–23:58: Customer data left in about five minutes. It was noticed on 12.24 about 21:50. [Reported]
- 12.24 22:27: External access was blocked and authentication tightened. Customers were told by text. [Reported]
- 12.27: A website notice was posted. It says no resident, account or card numbers were involved. [Reported]

## 2. Attack Techniques

- Some security settings in the rental system were weak, which allowed unauthorized outside access. [Reported] ([Daily Secu, prop rental firm The Prop hacked (2026.12.28)](https://www.dailysecu.com/news/articleView.html?idxno=210536))
- Where we looked: Daily Secu (citing the company notice).

## 3. Prevention Checkpoints

- **Management systems:** Check from outside for open admin screens and require login.
- **Memo fields:** Keep addresses and unreleased production details out of rental memos.

## References

- Daily Secu, prop rental firm The Prop hacked (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210536

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
