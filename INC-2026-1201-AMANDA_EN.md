# [Incident Record] Linkhub (링크허브) (dating app Amanda (아만다))

> Summary: Members' contact details, selfies, chats and location history; non-members' contact details. Unauthorized lookup of member information via a security vulnerability in an admin function.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1201-AMANDA |
| Target | Linkhub (dating app Amanda) |
| Category | Domestic |
| Occurred | 11.25 |
| Disclosed | 12.1 |
| Type | Exploitation of an admin function vulnerability |
| Damage | Members' contact details, selfies, chats and location history; non-members' contact details |
| Cause | Unauthorized lookup of member information via a security vulnerability in an admin function |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.25: Through the 29th, an external attacker exploited a security vulnerability in an admin function to access member information illegally, and the company confirmed this on the 30th. [Reported]
- 12.1: The company announced the incident and notified the leak of mobile phone numbers, emails, dates of birth, encrypted passwords, login authentication values, secret timeline and anonymous board posts with author-identifying information, location activity records and more. It reported to KISA and requested a police investigation. [Reported]
- 12.3: It revised the notice to reflect additional leaked items including profile photos, selfies for identity verification, acquaintances' contacts, matching and meeting records, religion and chat messages. [Reported]
- 12.11: It added to the notice the leak of mobile phone numbers and some names of non-members stored in members' address books. The scale of damage to members and non-members was not disclosed (cumulative members over 7 million). [Reported]

## 2. Attack Techniques

- An external attacker exploited a security vulnerability in Amanda's admin function to access member information illegally. Details of the vulnerability were not disclosed. [Reported] ([Dailysecu (데일리시큐), Dating app 'Amanda' with 7 million cumulative members hacked… even anonymous posts and location information leaked (2026.12.2)](https://www.dailysecu.com/news/articleView.html?idxno=209899))
- The company replaced all members' login authentication values, blocked external access to the photo storage, and fully replaced admin account and system passwords. [Reported] ([Dailysecu, Dating app Amanda hacking damage expands… even selfies for identity verification, acquaintances' contacts and chat messages leaked (2026.12.6)](https://www.dailysecu.com/news/articleView.html?idxno=210007))
- Through address books registered by members, even contact details of people who never signed up for the service were leaked. [Reported] ([Dailysecu, Dating app Amanda confirmed to have leaked even personal data of non-members who never signed up (2026.12.12)](https://www.dailysecu.com/news/articleView.html?idxno=210195))

## 3. Prevention Checkpoints

- **Admin functions:** Separate admin APIs from general app APIs and verify admin privileges on the server for every request (based on inferred path).
- **Photo storage:** Open selfie and profile photo buckets only via short-lived signed URLs instead of public URLs, and set alerts on bulk queries.
- **Data minimization:** Do not keep data the service does not need, such as non-member address books and withdrawn members' information; destroy it.

## References

- Dailysecu, Dating app 'Amanda' with 7 million cumulative members hacked… even anonymous posts and location information leaked (2026.12.2): https://www.dailysecu.com/news/articleView.html?idxno=209899
- Dailysecu, Dating app Amanda hacking damage expands… even selfies for identity verification, acquaintances' contacts and chat messages leaked (2026.12.6): https://www.dailysecu.com/news/articleView.html?idxno=210007
- Dailysecu, Dating app Amanda confirmed to have leaked even personal data of non-members who never signed up (2026.12.12): https://www.dailysecu.com/news/articleView.html?idxno=210195

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
