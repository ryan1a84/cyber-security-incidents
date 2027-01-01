# [Incident Record] Bullsone (불스원) (Bullsone Mall online store)

> Summary: Seven fields: IDs, member numbers, encrypted passwords and contacts; scale undisclosed. Likely exploited flaw; type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-BULLSONE-MALL |
| Target | Bullsone (불스원) (Bullsone Mall online store) |
| Category | Domestic |
| Occurred | 12.22 |
| Disclosed | 12.29 |
| Type | Web vulnerability |
| Damage | Seven fields: IDs, member numbers, encrypted passwords and contacts; scale undisclosed |
| Cause | Likely exploited flaw; type undisclosed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.22 08:16 to 13:27: Some member data leaked over 5 hours 11 minutes. [Reported]
- IDs, member numbers and join times were in plain text. Passwords, emails and phone numbers were encrypted. [Reported]
- The attack IP was blocked and the flaw found was fixed. Affected members see a pop-up at login. [Reported]

## 2. Attack Techniques

- The company says it fixed a flaw, so we read this as a web attack. The type and path are undisclosed. [Inferred] ([Naeoe Economic TV, Bullsone Mall open for over five hours (2026.12.29)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029896))
- Where we looked: Naeoe Economic TV.

## 3. Prevention Checkpoints

- **Bulk reads:** Cut off any IP that reads member data for hours.
- **Notice:** A login pop-up misses inactive members. Send email or text too.

## References

- Naeoe Economic TV, Bullsone Mall open for over five hours (2026.12.29): https://www.nbntv.co.kr/news/articleView.html?idxno=4029896

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
