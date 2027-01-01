# [Incident Record] JASSO (study abroad survey system, via Coresoft, Japan)

> Summary: 21 email addresses. Unauthorized access to the operating contractor; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-JASSO-CORESOFT |
| Target | JASSO (study abroad survey system, via Coresoft, Japan) |
| Category | Overseas |
| Occurred | 12.11 (confirmed) |
| Disclosed | 12.25 |
| Type | Supply chain |
| Damage | 21 email addresses |
| Cause | Unauthorized access to the operating contractor; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.11: Unauthorized access to the survey and event system was found and outside connections were cut. [Official]
- Scholarship data sits in another system and is unaffected. Some web forms were suspended. [Official]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([JASSO, notice on a leak via its contractor (2026.12)](https://www.jasso.go.jp/news/1218777_1579.html))
- Where we looked: JASSO notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Have contractors delete survey answers once a survey ends.

## References

- JASSO, notice on a leak via its contractor (2026.12): https://www.jasso.go.jp/news/1218777_1579.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
