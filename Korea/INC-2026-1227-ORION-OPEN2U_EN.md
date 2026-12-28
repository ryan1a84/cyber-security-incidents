# [Incident Record] Orion (오리온) (supplier cooperation portal)

> Summary: 2,440 records of supplier contacts and others; up to 12 items including resident, passport and account numbers. Misused cloud access rights; how they were taken is undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1227-ORION-OPEN2U |
| Target | Orion (오리온) (supplier cooperation portal) |
| Category | Domestic |
| Occurred | 12.23~12.24 |
| Disclosed | 12.27 |
| Type | Misused cloud access rights |
| Damage | 2,440 records of supplier contacts and others; up to 12 items including resident, passport and account numbers |
| Cause | Misused cloud access rights; how they were taken is undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.23–12.24: Outsiders entered the portal and some internal systems. It was reported to authorities on 12.24. [Reported]
- Attachments and posts submitted for vendor registration, bidding and proposals leaked, plus 65 staff contacts. [Reported]
- Some records include resident registration, driver license, passport and account numbers, education and career. [Reported]

## 2. Attack Techniques

- A third party downloaded stored attachments and viewed posts. The company revoked the misused cloud access rights. [Reported] ([Daily Secu, Orion supplier portal hacked (2026.12.27)](https://www.dailysecu.com/news/articleView.html?idxno=210522))
- How the rights were stolen and the cloud provider are undisclosed. [Reported] ([Daily Secu, Orion supplier portal hacked (2026.12.27)](https://www.dailysecu.com/news/articleView.html?idxno=210522))
- Where we looked: Daily Secu, Hankyung, Segye Ilbo.

## 3. Prevention Checkpoints

- **Attachment storage:** Use short-lived credentials for cloud storage and alert on bulk downloads.
- **Bid documents:** Accept only masked copies of ID numbers and delete them after review.

## References

- Daily Secu, Orion supplier portal hacked (2026.12.27): https://www.dailysecu.com/news/articleView.html?idxno=210522
- Hankyung, 2,440 records leaked at Orion (2026.12.27): https://www.hankyung.com/article/2026122737087

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
