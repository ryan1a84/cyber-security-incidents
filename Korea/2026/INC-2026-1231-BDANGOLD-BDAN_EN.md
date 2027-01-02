# [Incident Record] Bdangold (비단골드) (Bdan digital goods trading platform)

> Summary: IDs, birth dates, account and trade data, auth tokens possibly leaked; scale under investigation. Illegal outside access to part of the systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-BDANGOLD-BDAN |
| Target | Bdangold (비단골드) (Bdan digital goods trading platform) |
| Category | Domestic |
| Occurred | 12.28 (estimated) |
| Disclosed | 12.31 |
| Type | Unauthorized access |
| Damage | IDs, birth dates, account and trade data, auth tokens possibly leaked; scale under investigation |
| Cause | Illegal outside access to part of the systems; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.28: The illegal access is thought to have happened, and the company noticed it the same day. [Official]
- 12.31: A notice was posted. Names, gender and encrypted CI are also in scope. Items differ by customer. [Official]
- No direct access to the production database is confirmed. Whether data was sent out is under investigation. [Official]
- The platform has about 1.24 million cumulative members (as of 9.30). This is not the number affected. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. The suspected route was blocked and authentication tightened. [Official] ([Bdan, notice on the personal data leak (2026.12.31)](https://b-dan.kr/notice/863))
- Where we looked: the Bdan notice, DailySecu.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Look for token lookups in access logs first and revoke every issued token.
- **Trading platforms:** Re-verify identity, apart from login, for payout account changes and large transfers.

## References

- Bdan, notice on the personal data leak (2026.12.31): https://b-dan.kr/notice/863
- DailySecu, signs of a hack at trading platform Bdan (2027.1.1): https://www.dailysecu.com/news/articleView.html?idxno=210653

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
