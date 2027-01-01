# [Incident Record] ZIPAIR (airline, chat support system, Japan)

> Summary: About 97,000 chat records with name, email and booking number, incl. Korean chats. Third party accessed an external chat support system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1219-ZIPAIR-CHAT |
| Target | ZIPAIR (airline, chat support system, Japan) |
| Category | Overseas |
| Occurred | 2026.12 (access time undisclosed) |
| Disclosed | 12.19 |
| Type | Unauthorized access to vendor chat system |
| Damage | About 97,000 chat records with name, email and booking number, incl. Korean chats |
| Cause | Third party accessed an external chat support system |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.19: A notice was posted. Korean chats from 2024.6.3 to 2026.11.14 are covered. [Official]
- No leak of passports, card numbers or passwords was confirmed. Japanese, Korean, Thai and Chinese chat was suspended. [Official]

## 2. Attack Techniques

- A third party accessed the external chat system the airline uses. The vendor name and method are undisclosed. [Official] ([ZIPAIR notice (2026.12.19)](https://www.zipair.net/ko/important/470))
- Where we looked: ZIPAIR notice.

## 3. Prevention Checkpoints

- **Chat vendor:** Keep chat records for a short time. Four years of Japanese chats remained.
- **Passengers:** Warn passengers about impostors who know their booking number.

## References

- ZIPAIR notice (2026.12.19): https://www.zipair.net/ko/important/470

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
