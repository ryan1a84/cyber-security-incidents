# [Incident Record] DLT Partners (디엘티파트너스) (couple app Between)

> Summary: Users' account status, service use and purchase data; scale undisclosed. Unauthorized access to a data store; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-BETWEEN |
| Target | DLT Partners (디엘티파트너스) (couple app Between) |
| Category | Domestic |
| Occurred | 12.15 |
| Disclosed | 12.16 (KISA report); notice 12.18 |
| Type | Unauthorized access to data store |
| Damage | Account status, service use and purchase data; scale undisclosed |
| Cause | Outside attacker accessed a data store without authorization; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.15 about 13:00–17:00: An outside attacker accessed a data store without authorization. The company noticed at 14:24 and blocked the attacker's IP and external access to the store the same day. [Reported]
- 12.16: It reported to KISA. [Reported]
- 12.18: It posted a notice and emailed affected users. The leaked items are account status and service use and purchase data; the number of users was not disclosed. The notice did not say whether photos or chats were affected. Between is a couple app with over 10 million Google Play downloads. [Reported]

## 2. Attack Techniques

- Only that an outside attacker accessed a “data store” was disclosed; the intrusion method and vulnerability type are undisclosed. Blocking external access to the store suggests it may have been reachable from outside, but this is not confirmed. [Inferred] ([Dailysecu, 커플 앱 '비트윈' 해킹…이용자 개인정보 유출 (2026.12.21)](https://www.dailysecu.com/news/articleView.html?idxno=210410))
- Where we looked: Dailysecu report. The company notice itself was not obtained.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check that data stores are not directly reachable from the internet and that no access keys are left in the app or public repositories.
- **Notice:** State clearly in the notice whether the data users worry about most, such as photos and chats, was affected.

## References

- Dailysecu (데일리시큐), 커플 앱 '비트윈' 해킹…이용자 개인정보 유출 (2026.12.21): https://www.dailysecu.com/news/articleView.html?idxno=210410

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
