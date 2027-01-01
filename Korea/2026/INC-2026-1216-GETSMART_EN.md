# [Incident Record] GetSmart (겟스마트) (corporate training platform admin site)

> Summary: Members' names, contact details, employee numbers, departments, test results, etc.; scale undisclosed. Admin site accessed with an access key leaked in a breach of the cloud management provider.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-GETSMART |
| Target | GetSmart (corporate training platform admin site) |
| Category | Domestic |
| Occurred | 12.13 |
| Disclosed | 12.16 |
| Type | Supply chain (outsourced cloud management) |
| Damage | Members' names, contact details, employee numbers, departments, test results, etc.; scale undisclosed |
| Cause | Admin site accessed with an access key leaked in a breach of the cloud management provider |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.6: A security incident at the external cloud management service the company used leaked a cloud access key. The provider's name was not disclosed. [Reported]
- 12.13–12.14: Abnormal access to the admin site continued for about 11 hours, from 11:17 p.m. to 10:11 a.m. the next day. Detected at 4 p.m. on 12.14; reported to the PIPC and KISA on 12.15. [Reported]
- 12.16: A leak notice was posted. Affected items: user IDs, names, mobile numbers, emails, dates of birth, employee numbers, companies, departments, job grades, course and test results, and some password hash values. The number of affected members was not disclosed. [Reported]
- 12.28: Data of GS Class, which GS25 uses to train store owners, was also reported leaked. The number of owners is being checked; GS25 says GetSmart has over 100 clients. [Reported]

## 2. Attack Techniques

- The access key leaked in the external cloud management service breach was actually used in the attack, and the attacker also exploited a security vulnerability in the admin site. [Reported] ([Dailysecu (데일리시큐), Corporate training platform GetSmart hacked… member data stolen via leaked external cloud access key (2026.12.17)](https://www.dailysecu.com/news/articleView.html?idxno=210290))
- The company reset administrator account passwords and two-factor authentication, terminated login sessions, and replaced the authentication keys used for sending mail and notifications. [Reported] ([Boannews (보안뉴스), Another supply chain incident... personal data leak at corporate training platform GetSmart (2026.12.17)](https://www.boannews.com/news/articleView.html?idxno=148072))
- Where we looked: Dailysecu and Boannews reports.

## 3. Prevention Checkpoints

- **Rotating outsourced processor keys:** When the cloud management provider reports an incident, rotate access keys that same day. In this case there was a week between the key leak (12.6) and the attack (12.13).
- **Admin site:** Make IP restrictions and two-factor authentication the default for the admin site.
- **Key permissions:** Scope cloud keys given to outsourced processors to only the resources needed, and set expiry dates.

## References

- Dailysecu, Corporate training platform GetSmart hacked… member data stolen via leaked external cloud access key (2026.12.17): https://www.dailysecu.com/news/articleView.html?idxno=210290
- Boannews, Another supply chain incident... personal data leak at corporate training platform GetSmart (2026.12.17): https://www.boannews.com/news/articleView.html?idxno=148072
- Newspim, Operator of training platform used by GS25 hacked (2026.12.28): https://www.newspim.com/news/view/20261228001097

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
