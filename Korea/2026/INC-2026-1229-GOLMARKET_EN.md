# [Incident Record] Golmarket (골마켓) (golf goods and booking platform)

> Summary: Emails, mobile numbers, IDs, encrypted passwords, sign-up dates of some members; scale undisclosed. Abnormal external access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-GOLMARKET |
| Target | Golmarket (골마켓) (golf goods and booking platform) |
| Category | Domestic |
| Occurred | 12.27 |
| Disclosed | 12.29 |
| Type | Abnormal external access |
| Damage | Emails, mobile numbers, IDs, encrypted passwords, sign-up dates of some members; scale undisclosed |
| Cause | Abnormal external access; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.27, 11:10–14:45: Abnormal access lasted about 3 hours 35 minutes. [Reported]
- 12.29: The company posted a notice, opened a lookup page, and reported to KISA and the PIPC. [Reported]
- Names, addresses, account numbers and resident numbers were not included. Whether former members are included is undisclosed. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. The password encryption method was not given either. [Reported] ([DailySecu, Golf platform Golmarket hacked (2026.12.30)](https://www.dailysecu.com/news/articleView.html?idxno=210603))
- Where we looked: DailySecu, a tracking site.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Alert on sessions that read many member records in a short time.
- **Passwords:** Confirm that passwords use a salted one-way hash (bcrypt, Argon2).

## References

- DailySecu, Golf platform Golmarket hacked (2026.12.30): https://www.dailysecu.com/news/articleView.html?idxno=210603

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
