# [Incident Record] Glowdayz (글로우데이즈) (Glowpick profile API, separate case)

> Summary: 83,858 customers' names, phones and addresses; 50,203 more possible. Profile API returned others' names and contacts; scraped automatically.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-GLOWPICK-API |
| Target | Glowdayz (글로우데이즈) (Glowpick profile API, separate case) |
| Category | Domestic |
| Occurred | 2021.12.28 |
| Disclosed | 12.28 |
| Type | Unauthorized API access |
| Damage | 83,858 customers' names, phones and addresses; 50,203 more possible |
| Cause | Profile API returned others' names and contacts; scraped automatically |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Scraping happened three times: 2021.12.28, 2024.4.1 to 8.12, and 2026.6.20 to 12.17. [Official]
- It was fixed on 12.17 and sized on 12.27. The company reported it on 12.28 and posted a notice on 12.29. [Official]
- 134,061 profiles were viewed. This is separate from the admin system breach that exposed 1.17 million members (INC-2026-1223-GLOWPICK). [Official]

## 2. Attack Techniques

- The profile page and API sent names, phones and addresses even to other people's requests. The screen did not show them. [Official] ([Glowpick, personal data leak notice (2026.12.29)](https://www.glowpick.com/notices/1395))
- An outsider collected them with an automated program. Who is unknown. [Official] ([Glowpick, personal data leak notice (2026.12.29)](https://www.glowpick.com/notices/1395))
- Where we looked: Glowpick notice, Daily Secu.

## 3. Prevention Checkpoints

- **API responses:** Drop fields the screen does not use. Check raw responses before release.
- **Scraping:** Block requests that walk through member numbers. This one surfaced after five years.

## References

- Glowpick, personal data leak notice (2026.12.29): https://www.glowpick.com/notices/1395
- Daily Secu, 83,858 more Glowpick users leaked (2026.12.29): https://www.dailysecu.com/news/articleView.html?idxno=210590

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
