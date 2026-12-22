# [Incident Record] Fanbox (팬박스)

> Summary: All existing members and some non-member order recipients, including admin passwords in plain text. Admin account hijacked through a flaw in mobile search.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-FANBOX |
| Target | Fanbox (팬박스) |
| Category | Domestic |
| Occurred | 12.3 |
| Disclosed | 12.17 |
| Type | Web flaw (admin account hijacked) |
| Damage | All members and some non-members; order, settlement and seller data; admin passwords in plain text |
| Cause | Flaw in mobile product search exploited to hijack an admin account |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-21 |

## 1. Incident Overview

- 12.3 06:12–17:01: The attack continued. The company noticed it at 23:22 the same day and blocked the attack path six minutes later. [Reported]
- 12.4 morning: Access log analysis showed unauthorized access to the admin screens, and the company reported to KISA the same day. [Reported]
- 12.17: It posted the leak and an apology on its website. Affected are all members who joined before 15:03 on 12.3 and some non-member order recipients; the total number was not disclosed. [Reported]
- Leaked items: member ID, name, contact, email, address, points, total purchases, admin notes and some encrypted passwords; order data from 11.11 to 12.3; settlement records and seller data since 9.1 (business numbers and account numbers partly masked); admin account ID, name and unencrypted password. The company said resident registration numbers and card data were not included. [Reported]

## 2. Attack Techniques

- A security flaw in the mobile product search function was used to hijack an admin account and to view and download member, order, settlement and seller data. The flaw type was not disclosed. [Reported] ([Dailysecu (데일리시큐), Fanbox hacked… all existing members affected, admin passwords exposed in plain text (2026.12.20)](https://www.dailysecu.com/news/articleView.html?idxno=210378))
- Admin passwords were stored unencrypted. The company changed and encrypted them and added two-factor authentication. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210378))
- How the search flaw led to an admin account (for example by reading the admin table) was not explained. [Inferred]
- Where we looked: Dailysecu report. The company's original notice was not obtained.

## 3. Prevention Checkpoints

- **Search function:** Handle mobile search input with parameterized queries and limit what responses can return. (based on inferred path)
- **Admin accounts:** Store admin passwords as hashes and put two-factor authentication and location limits on admin screens.
- **Detection:** Alert at once on bulk lookups and downloads in admin screens.

## References

- Dailysecu (데일리시큐), Fanbox hacked… all existing members affected, admin passwords exposed in plain text (2026.12.20): https://www.dailysecu.com/news/articleView.html?idxno=210378

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
