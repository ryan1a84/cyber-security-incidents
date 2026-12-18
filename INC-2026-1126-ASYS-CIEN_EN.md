# [Incident Record] Eisys (에이시스) (Ci-en, Japan)

> Summary: Undisclosed. Exploitation of a system flaw.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1126-ASYS-CIEN |
| Target | Eisys (Ci-en, Japan) |
| Category | Overseas Game Company |
| Occurred | 11.24 |
| Disclosed | 11.26 |
| Type | - |
| Damage | Undisclosed |
| Cause | Exploitation of a system flaw |
| Impact Scale | - |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Few disclosed the intrusion path, but the pattern is clear just from combining what was made public.

## 2. Attack Techniques

- During the same flaw-fix maintenance, a flaw allowing third parties to obtain free ticket codes was also fixed. [Official] ([Ci-en notice, Fraudulent use of free ticket codes (2026.11.25)](https://info.eisys.co.jp/cien/8c786c900515d99d))
- Third parties took free ticket codes issued by creators and used them fraudulently. [Official] ([Ci-en notice, Fraudulent use of free ticket codes (2026.11.25)](https://info.eisys.co.jp/cien/8c786c900515d99d))
- All free ticket codes issued before the November 24 maintenance were invalidated. [Official] ([Ci-en notice, Fraudulent use of free ticket codes (2026.11.25)](https://info.eisys.co.jp/cien/8c786c900515d99d))
- Emergency maintenance halting all functions began at 15:00 on November 24. [Reported] ([atsoho, Ci-en possible data leak summary (2026.12.7)](https://atsoho.com/blog/ci-en-eisys-data-breach))
- The specifics of the 'system flaw' that caused the personal data leak were not disclosed. [Official] ([Eisys, Notice on possible Ci-en personal data leak (2026.11.25)](https://www.eisys.co.jp/news/1795))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing authorization checks on functions that return member data. (based on inferred path)
- **Free ticket codes:** Restrict creator-issued ticket codes to designated recipients only.

## References

- GameBusiness.jp, Eisys Ci-en unauthorized access (2026.11.26): https://www.gamebusiness.jp/article/2026/11/26/28869.html
- Ci-en notice, Fraudulent use of free ticket codes (2026.11.25): https://info.eisys.co.jp/cien/8c786c900515d99d
- atsoho, Ci-en possible data leak summary (2026.12.7): https://atsoho.com/blog/ci-en-eisys-data-breach
- Eisys, Notice on possible Ci-en personal data leak (2026.11.25): https://www.eisys.co.jp/news/1795

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
