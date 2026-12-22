# [Incident Record] KG Eduone (KG에듀원) (savings bank training management site)

> Summary: Savings bank employees' bank names, positions and names; scale undisclosed. External hack of the training management site; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1118-KG-EDUONE |
| Target | KG Eduone (savings bank training management site) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.18 |
| Type | Website hack |
| Damage | Savings bank employees' bank names, positions and names; scale undisclosed |
| Cause | External hack of the training management site; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.18: The Korea Federation of Savings Banks (저축은행중앙회) posted a 'Notice to beware of secondary damage from impersonation of savings bank employees'. [Reported]
- 11.19: The Federation said the savings bank training management site operated by KG Eduone was hacked externally, leaking some employees' savings bank names, positions and names, and that it is a system separate from the financial transaction network. [Reported]

## 2. Attack Techniques

- The number affected and the intrusion method were not confirmed; the leak point was said to be a separate training system run by an external company. [Reported] ([Saturday Economy (토요경제), Savings bank training site run by KG Eduone hacked… employee personal data leaked (2026.11.19)](https://sateconomy.co.kr/news/view/1065619300727096))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Saturday Economy; reports on savings bank hacking

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check administrator accounts and web vulnerabilities of the outsourced training site, and confirm that stored employee data is minimized.
- **Reduce damage:** Maintain customer notices and main-number verification procedures in preparation for impersonation contacts using leaked employee names and positions.

## References

- Saturday Economy, Savings bank training site run by KG Eduone hacked… employee personal data leaked (2026.11.19): https://sateconomy.co.kr/news/view/1065619300727096

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
