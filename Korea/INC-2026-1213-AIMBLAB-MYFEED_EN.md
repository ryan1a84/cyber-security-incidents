# [Incident Record] Aimblab (에임비랩) (feed management platform MyFeed)

> Summary: Names, contacts, addresses and emails of members and pre-registrants; scale undisclosed. Lookup function abused with an overseas automation tool; unauthorized login to some accounts.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1213-AIMBLAB-MYFEED |
| Target | Aimblab (feed management platform MyFeed) |
| Category | Domestic |
| Occurred | 12.10 |
| Disclosed | 12.13 |
| Type | Abnormal access with automation tool |
| Damage | Names, contacts, addresses and emails of members and pre-registrants; scale undisclosed |
| Cause | Lookup function abused with an overseas automation tool; unauthorized login to some accounts |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-18 |

## 1. Incident Overview

- 12.10: From 11:49 a.m. to 2:34 p.m., there was abnormal access from overseas using an automated attack tool. The company detected and blocked it the same day and reported to KISA. [Reported]
- 12.13: A leak notice was posted on the website. Names, mobile phones, addresses, emails and IDs of full members and pre-registrants are affected. The total number of people was not disclosed. [Reported]
- 12.17: The original source was confirmed by a Dailysecu (데일리시큐) report, so this was moved from 'cases not included in the table (original source unconfirmed)' into the table.

## 2. Attack Techniques

- The attacker used some of the service's lookup functions to view member and pre-registrant information, and logged in to some accounts without authorization. The vulnerability type was not disclosed. [Reported] ([Dailysecu, Smart feed management platform MyFeed hacked… personal information of members and pre-registrants leaked (2026.12.17)](https://www.dailysecu.com/news/articleView.html?idxno=210317))
- The company strengthened authentication and access control on lookup functions, fixed per-account permission checks and password rules, and is adding login lockout and anomalous login detection. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210317))
- Where we looked: Dailysecu report.

## 3. Prevention Checkpoints

- **Lookup functions:** Require login and identity verification on lookup functions that return personal information. (based on inferred path)
- **Automated attacks:** Set lockout on failed logins and block repeated requests from overseas IPs.

## References

- Dailysecu, Smart feed management platform MyFeed hacked… personal information of members and pre-registrants leaked (2026.12.17): https://www.dailysecu.com/news/articleView.html?idxno=210317

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
