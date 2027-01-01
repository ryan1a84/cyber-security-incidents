# [Incident Record] Creek & River Entertainment (크릭앤리버엔터테인먼트) (media staffing)

> Summary: Name, plaintext password, plaintext resident number, resume, pay and partial account data; scale undisclosed. Illegal access from an overseas IP; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-CREEK-AND-RIVER-ENT |
| Target | Creek & River Entertainment (크릭앤리버엔터테인먼트) (media staffing) |
| Category | Domestic |
| Occurred | 12.10 |
| Disclosed | 12.21 |
| Type | Illegal outside access |
| Damage | Name, plaintext password, plaintext resident number, resume, pay and partial account data; scale undisclosed |
| Cause | Illegal access from an overseas IP; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.10: Illegal access came from an overseas IP. It took about ten days to confirm the leak. [Reported]
- 12.21: The leak was disclosed. Passwords and resident numbers were not encrypted. The DB server was stopped. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([IT Daily, Creek & River Entertainment hacked; passwords and resident numbers unencrypted (2026.12.21)](https://www.itdaily.kr/news/articleView.html?idxno=243838))
- Where we looked: IT Daily, Economic Review.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Block outside routes to the DB server and overseas IP access.
- **Resident numbers and passwords:** Encrypt resident numbers, hash passwords and delete resumes after hiring ends.

## References

- IT Daily, Creek & River Entertainment hacked; passwords and resident numbers unencrypted (2026.12.21): https://www.itdaily.kr/news/articleView.html?idxno=243838
- Economic Review, Creek & River Entertainment leaks names, IDs, passwords and resident numbers (2026.12.21): https://www.econovill.com/news/articleView.html?idxno=761753

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
