# [Incident Record] Hankyung.com (한경닷컴) (integrated member management system)

> Summary: Emails and some mobile numbers used as member IDs; scale undisclosed. Abnormal access to the integrated member management system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-HANKYUNG-COM |
| Target | Hankyung.com (한경닷컴) (integrated member management system) |
| Category | Domestic |
| Occurred | 12.7 |
| Disclosed | 12.21 |
| Type | Unauthorized access (path undisclosed) |
| Damage | Emails (and some mobile numbers) used as member IDs; scale undisclosed |
| Cause | Abnormal access to the integrated member management system; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.7: There was abnormal access to the integrated member management system. [Reported]
- 12.18: The leak was identified, about 11 days after it happened. [Reported]
- 12.21: It posted a notice titled “Personal data leak notice and apology” and notified members by email and text. The exposed item is the email address used as member ID (for some, the mobile number used as ID); the number of people was not disclosed. It reported to the PIPC and KISA. [Reported]
- On the same day (12.7) the group's English platform KED Global was also attacked through a cloud server (INC-2026-1218-HANKYUNG-KED-GLOBAL). The systems, leaked items and detection dates differ, so they are recorded separately; reports do not say whether it was one attack. [Inferred]

## 2. Attack Techniques

- Only “abnormal access” to the integrated member management system was disclosed; the intrusion method and vulnerability type are undisclosed. Measures included tighter admin access control, account cleanup, password changes and a vulnerability check. [Reported] ([ZDNet Korea, 한경닷컴, 통합회원 시스템 해킹에 개인정보 털려 (2026.12.21)](https://zdnet.co.kr/view/?no=20261221141524))
- Where we looked: ZDNet Korea report. The Hankyung.com notice itself was not obtained.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking admin accounts and access paths to the member system. The company itself tightened admin access control first.
- **Detection:** Alert at once on unusual member DB lookups. This one took 11 days to identify.

## References

- ZDNet Korea (지디넷코리아), 한경닷컴, 통합회원 시스템 해킹에 개인정보 털려 (2026.12.21): https://zdnet.co.kr/view/?no=20261221141524

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
