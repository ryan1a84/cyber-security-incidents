# [Incident Record] Seoul National University TEPS Committee (서울대 텝스관리위원회) (TEPS website)

> Summary: 6 items incl. member ID, name, date of birth, mobile; scale undisclosed. External attacks on the website for more than two days; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1219-SNU-TEPS |
| Target | Seoul National University TEPS Committee (서울대 텝스관리위원회) (TEPS website) |
| Category | Domestic |
| Occurred | 12.14–12.16 |
| Disclosed | 12.19 |
| Type | External attack on website |
| Damage | 6 items incl. member ID, name, date of birth, mobile; scale undisclosed |
| Cause | Abnormal external access and attacks on the website; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-20 |

## 1. Incident Overview

- 12.14 00:17 – 12.16 10:30: Abnormal external access and attacks continued. [Reported]
- 12.17 around 15:00: The committee became aware of the breach, blocked access to the web service and reported to KISA and others. [Reported]
- 12.19: It announced the leak. The 6 items are ID, name, date of birth, mobile number, sign-up time and an internal management number; the total number of affected members was not disclosed. [Reported]
- It suspended the website and extended registration for the 414th regular test (2027.1.9) to 12.27. [Reported]

## 2. Attack Techniques

- The initial access path and whether passwords or test scores also leaked are unconfirmed. The attacks lasted more than two days and were noticed a day after they ended. [Reported] ([Dailysecu, Seoul National University TEPS website hacked… members’ personal data leaked (2026.12.19)](https://www.dailysecu.com/news/articleView.html?idxno=210361))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
- Where we looked: Dailysecu report. The committee’s original notice was not obtained.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check authentication/authorization and request rate limits on the website’s member lookup and login functions.
- **Detection:** The attack running more than two days was caught only after it ended, so watch web firewall and access log alerts in real time.

## References

- Dailysecu, Seoul National University TEPS website hacked… members’ personal data leaked (2026.12.19): https://www.dailysecu.com/news/articleView.html?idxno=210361

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
