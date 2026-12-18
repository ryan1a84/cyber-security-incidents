# [Incident Record] MyRealTrip (마이리얼트립) (travel platform)

> Summary: Member data and some passport numbers, scale undisclosed. Abnormal external access, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1029-MYREALTRIP |
| Target | MyRealTrip (travel platform) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.29 |
| Type | Unauthorized access (path undisclosed) |
| Damage | Member data and some passport numbers, scale undisclosed |
| Cause | Abnormal external access, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.25: Confirmed a personal data leak due to abnormal access by an unauthorized outside party. [Official]
- 10.29: Posted a notice on the homepage announcing the leak of name, email, mobile number, date of birth, gender, encrypted password, and for some users passport number and expiry date. Said payment methods and booking history were not included. [Official]
- 10.29: Reported that the company notified the relevant authorities. The number of affected people was not disclosed. [Reported]

## 2. Attack Techniques

- The company said only that an unauthorized outside party abnormally accessed the system and did not disclose the path. [Reported] ([SBS Biz, This travel platform had names, phone numbers, passport numbers, dates of birth stolen (2026.10.29)](https://biz.sbs.co.kr/amp/article/20000342904))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: SBS Biz; web search (MyRealTrip leak)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review authentication and object-level authorization checks on booking/member APIs that handle passport data, and administrator account access records.
- **Cause undisclosed:** Identify users whose passport numbers leaked, notify them individually, and advise on reissuance and impersonation contact warnings.

## References

- SBS Biz, This travel platform had names, phone numbers, passport numbers, dates of birth stolen (2026.10.29): https://biz.sbs.co.kr/amp/article/20000342904
- SBS Biz, MyRealTrip personal data leak… even passport numbers stolen (2026.10.29): https://biz.sbs.co.kr/amp/article/20000342909

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
