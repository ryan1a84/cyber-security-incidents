# [Incident Record] Toss Securities (토스증권) (public survey linked to payee list)

> Summary: 997 payees: names and partly masked account numbers. Payee list lookup wrongly linked to a public survey.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-TOSS-SECURITIES-SURVEY |
| Target | Toss Securities (토스증권) (public survey linked to payee list) |
| Category | Domestic |
| Occurred | 12.17 |
| Disclosed | 12.29 |
| Type | Security misconfiguration |
| Damage | 997 payees: names and partly masked account numbers |
| Cause | Payee list lookup wrongly linked to a public survey |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.17: The first abnormal lookup came from outside. It repeated until the block on 12.26. [Reported]
- At least five middle digits of the account numbers were masked. No sign of a breach in trading systems was found. [Reported]
- The headcount is from a tracking site quoting the company notice. [Reported]

## 2. Attack Techniques

- A public survey page had the settlement payee lookup attached. The list was visible without login. [Reported] ([Boannews, Toss Securities data leak (2026.12.29)](https://www.boannews.com/news/articleView.html?idxno=148316))
- Where we looked: Boannews, a tracking site. The company notice text did not load.

## 3. Prevention Checkpoints

- **Public forms:** Review data sources linked to a survey or form before publishing.
- **Repeated lookups:** Cap repeated lookups from one IP. This one ran for nine days.

## References

- Boannews, Toss Securities data leak (2026.12.29): https://www.boannews.com/news/articleView.html?idxno=148316
- Leaked Today, Toss Securities summary (2026.12.29): https://today-leaked.web.app/breach/tossinvest-2026-12/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
