# [Incident Record] KG F&B (KG에프앤비) (Hollys Membership)

> Summary: About 2.76 million records (including duplicates): IDs, passwords, addresses, DI, etc. Old membership temporary files exposed during cloud access aimed at cryptomining.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1016-HOLLYS |
| Target | KG F&B (Hollys Membership) |
| Category | Domestic |
| Occurred | 9.3 |
| Disclosed | 10.16 |
| Type | Unauthorized cloud access |
| Damage | About 2.76 million records (including duplicates): IDs, passwords, addresses, DI, etc. |
| Cause | Old membership temporary files exposed during cloud access aimed at cryptomining |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 9.3: The company estimated that there was abnormal access to the cloud service used by the membership system for about a month, from September 3 to October 7. [Official]
- 10.16: Hollys (할리스) confirmed the unauthorized access and leak and posted a notice on its website at around 9:36 p.m. [Official]
- 10.18: Customers were notified individually by text message, and on the same day the mobile and PC websites were temporarily inaccessible. [Reported]
- 10.19: It was reported that the figure based on the KISA report is about 2.76 million records (cumulative from 2009 to February 11, 2020, including duplicates), and that the exact scale is being checked. [Reported]

## 2. Attack Techniques

- The company said the attacker abnormally accessed the cloud service for cryptocurrency mining. [Official] ([Yonhap News (연합뉴스), Hollys leaks 2.76 million personal data records… 'access for cryptocurrency mining' (Roundup 3) (2026.10.19)](https://supple.kr/news/cmvey74fy00bbl5syxkuwy7tm))
- The leaked data was not the production DB but a temporary data file provided during a past membership service overhaul that remained in the cloud. [Official] ([Yonhap News, Hollys leaks 2.76 million personal data records… 'access for cryptocurrency mining' (Roundup 3) (2026.10.19)](https://supple.kr/news/cmvey74fy00bbl5syxkuwy7tm))
- The leaked items are 9, including ID, password, name, date of birth, phone number, address, email and duplicate-registration verification information (DI). [Reported] ([Yonhap News, Hollys leaks 2.76 million personal data records… 'access for cryptocurrency mining' (Roundup 3) (2026.10.19)](https://supple.kr/news/cmvey74fy00bbl5syxkuwy7tm))

## 3. Prevention Checkpoints

- **Cloud storage:** Delete temporary data files created during service overhauls or migrations right after the work, and if retention is needed, put them on the asset inventory with encryption and access control.
- **Cloud accounts:** Catch abnormal resource use, such as creation of mining instances, with cost and usage alerts to detect a breach early.
- **Member DB:** Check whether data of withdrawn and dormant members and near-plaintext passwords are retained, to reduce the impact scope of a leak.

## References

- Yonhap News, Hollys leaks 2.76 million personal data records… 'access for cryptocurrency mining' (Roundup 3) (2026.10.19): https://supple.kr/news/cmvey74fy00bbl5syxkuwy7tm

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
