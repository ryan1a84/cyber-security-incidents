# [Incident Record] dk techin (디케이테크인) (Smart Civil Service demo and Smart Village Broadcast)

> Summary: Demo users' contacts, village broadcast admins' accounts and passwords; scale undisclosed. Illegal outside access to two systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-DKTECHIN-SMARTADMIN |
| Target | dk techin (디케이테크인) (Smart Civil Service demo and Smart Village Broadcast) |
| Category | Domestic |
| Occurred | 12.21 (confirmed) |
| Disclosed | 12.24 |
| Type | Unauthorized access |
| Damage | Demo users' contacts, village broadcast admins' accounts and passwords; scale undisclosed |
| Cause | Illegal outside access to two systems; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- 12.21: Illegal access and a leak were confirmed at the Smart Civil Service demo and the Smart Village Broadcast admin system. [Reported]
- 12.24: A leak notice was posted on its website. It said the access path was blocked. [Reported]
- The demo service lost names, birth dates, mobile numbers, KakaoTalk channel identifiers and regions. [Reported]
- The broadcast system lost admins' names, IDs, emails, mobiles, departments, titles and passwords, and some permission groups. Whether passwords were encrypted is undisclosed. [Reported]
- The systems differ from the November KakaoWork incident (INC-2026-1113-KAKAOWORK). No link has been confirmed. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. The notice also omits the time of attack and number affected. [Reported] ([DailySecu, Kakao unit dk techin hacked again (2026.12.26)](https://www.dailysecu.com/news/articleView.html?idxno=210500))
- Where we looked: DailySecu, two web searches (no further reports). The company notice itself was not obtained.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Broadcast admins should change passwords and check broadcast and setting-change logs.
- **Demo environments:** Keep real user data out and close outside access when the demo ends.
- **Emergency broadcast:** Require a second admin's approval before broadcasting.

## References

- DailySecu, Kakao unit dk techin hacked again (2026.12.26): https://www.dailysecu.com/news/articleView.html?idxno=210500

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
