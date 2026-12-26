# [Incident Record] Japan Football Association (official app JFA Passport, Japan)

> Summary: About 2.5 million JFA ID member records possibly leaked. Stolen app credentials used to reach member data, source unknown.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1017-JFA-PASSPORT |
| Target | Japan Football Association (official app JFA Passport, Japan) |
| Category | Overseas |
| Occurred | 10.17 |
| Disclosed | 10.17 |
| Type | Data leak |
| Damage | About 2.5 million JFA ID member records possibly leaked |
| Cause | Stolen app credentials used to reach member data, source unknown |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The Japan Football Association announced on October 17 that its official app JFA Passport had been accessed without authorization from about 3:25 am to 7:00 pm that day. All functions were back on October 22. [Reported]
- It first said no leak had been confirmed, but its fourth report on December 9 said a leak of about 2.5 million member records could not be ruled out. JFA ID members who never used the app are included. [Reported]
- Name, birth date and prefecture are common to all. Referees and coaches also have registration numbers and licence details, and app users membership photos. Card data, emails and passwords are not included. [Reported]

## 2. Attack Techniques

- A third party obtained the app's authentication credentials and could view or take member data under certain conditions. When and how they were obtained is not known. [Reported] ([Techno-Edge, about 2.5 million Japan Football Association member records may have leaked (2026.12)](https://www.techno-edge.net/article/2026/12/10/5963.html))
- The association checked all access logs since the feature launched and found no sign of data going outside. [Reported] ([Techno-Edge, about 2.5 million Japan Football Association member records may have leaked (2026.12)](https://www.techno-edge.net/article/2026/12/10/5963.html))
- Where we looked: Techno-Edge, ScanNetSecurity.

## 3. Prevention Checkpoints

- **App credentials:** Do not embed fixed keys in the app. Have the server issue short-lived tokens per user.
- **Per-member checks:** Make APIs return only the token owner's data and test whether another member's ID can be queried.
- **Data linkage:** Keep records of members who do not use the app out of reach of the app server.

## References

- Techno-Edge, about 2.5 million Japan Football Association member records may have leaked (2026.12.10): https://www.techno-edge.net/article/2026/12/10/5963.html
- ScanNetSecurity, unauthorized access to official app JFA Passport (2026.12.23): https://scan.netsecurity.ne.jp/article/2026/12/23/57131.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
