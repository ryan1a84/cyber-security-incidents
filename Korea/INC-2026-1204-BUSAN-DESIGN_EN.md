# [Incident Record] Busan Design Promotion Agency (부산디자인진흥원) (Asia Design Platform)

> Summary: Possible leak of member information and attached supporting documents; scale undisclosed. Attachment files downloaded through unauthorized external access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-BUSAN-DESIGN |
| Target | Busan Design Promotion Agency (Asia Design Platform) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.4 |
| Type | Unauthorized external access |
| Damage | Possible leak of member information and attached supporting documents; scale undisclosed |
| Cause | Attachment files downloaded through unauthorized external access; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.3: The agency became aware of the breach, suspended the service, reported to the relevant authorities and reported to Busan City. The breach investigation period is 10.3–12.4. [Reported]
- 12.4: In Notice No. 2026-191, 'Notice of possible personal data leak and guidance on damage prevention', it disclosed unauthorized access by an external attacker, unauthorized download of some attachment files, and signs of unauthorized access to the DB and server, and blocked outbound communication from the affected server. [Reported]
- 12.4: Items possibly leaked are ID, name, date of birth, contact number, email, address, password-related information, and personal information in supporting documents uploaded by members (possibly unique identifiers such as resident registration numbers, and financial information). The number of victims was not disclosed. [Reported]

## 2. Attack Techniques

- An external attacker gained unauthorized access to the system and downloaded some attachment files, and there are also signs of unauthorized access to the DB and server, but the attack path and cause were not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Busan Design Promotion Agency's Asia Design Platform hacked… personal data leak confirmed, service fully suspended (2026.12.7)](https://www.dailysecu.com/news/articleView.html?idxno=210045))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu original article; no company notice or regulator link in the article body

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check that attachment storage sits outside the web root and is served only after owner permission validation, and that web shell execution is blocked in the upload path (based on inferred path).
- **Cause undisclosed:** Set a retention period for supporting documents uploaded by members after review and destroy them, and apply two-factor authentication and access IP restrictions to server admin accounts.

## References

- Dailysecu, [Exclusive] Busan Design Promotion Agency's Asia Design Platform hacked… personal data leak confirmed, service fully suspended (2026.12.7): https://www.dailysecu.com/news/articleView.html?idxno=210045

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
