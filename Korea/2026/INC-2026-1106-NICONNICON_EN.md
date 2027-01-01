# [Incident Record] Double NC (더블엔씨) (gift voucher trading platform Nicon Naecon (니콘내콘))

> Summary: Names, contact details, dates of birth and account information may have been viewed; scale undisclosed. Abnormal external access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1106-NICONNICON |
| Target | Double NC (gift voucher trading platform Nicon Naecon) |
| Category | Domestic |
| Occurred | 10.29 |
| Disclosed | 11.6 |
| Type | Abnormal external access |
| Damage | Names, contact details, dates of birth and account information may have been viewed; scale undisclosed |
| Cause | Abnormal external access; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.29: Abnormal external access occurred through the 30th. [Official]
- 11.1: The operator said it had completed remediation. [Official]
- 11.6: Via KakaoTalk notification, it told members that their name, mobile phone number, date of birth, gender, account information and Nicon Money balance may have been viewed. [Official]

## 2. Attack Techniques

- Abnormal external access occurred from October 29 to 30, and the operator did not answer questions about how the leak happened. [Reported] ([KPI News (KPI뉴스), [Exclusive] Gift voucher trading platform 'Nicon Naecon' suffers personal data leak (2026.11.6)](https://www.kpinews.kr/newsView/1065576341917452))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: KPI News; Dailysecu (데일리시큐) and Boannews (보안뉴스) searches

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check permission validation and call rate limits on the lookup APIs that handle member account information.
- **Reduce damage:** Display account information masked, and store the original separately encrypted.

## References

- KPI News, [Exclusive] Gift voucher trading platform 'Nicon Naecon' suffers personal data leak (2026.11.6): https://www.kpinews.kr/newsView/1065576341917452

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
