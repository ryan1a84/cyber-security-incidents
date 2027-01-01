# [Incident Record] Mathpresso (매스프레소) (AI learning app QANDA (콴다))

> Summary: 124,748 records (9,490 + 115,258 more), students' contact details, AI tutor conversations, exam papers, etc. Authorization check flaws, authentication bypass and internal inspection tools exposed externally.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-MATHPRESSO-QANDA |
| Target | Mathpresso (AI learning app QANDA) |
| Category | Domestic |
| Occurred | 12.5–12.14 |
| Disclosed | 12.17 |
| Type | Access permission check flaw |
| Damage | 124,748 records (9,490 + 115,258 more), students' contact details, AI tutor conversations, exam papers, etc. |
| Cause | Authorization check flaws, authentication bypass and internal inspection tools exposed externally |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.5–12.14: An external attacker exploited several flaws in the service and took member data. [Reported]
- 12.17: The company announced the leak of data on 9,490 members: 6,261 from the exam preparation service, 2,717 usage records (name, email, mobile phone, guardian's number, login token, etc.), 482 from the AI tutor (conversation content), and others. [Reported]
- 12.17: It said passwords, card numbers, account numbers and resident registration numbers were not leaked. It reported to KISA and the PIPC. [Reported]
- 12.24: The company said 115,258 more members were affected by the same intrusion: names, emails, social login identifiers and more. For 109,576 of them only some items leaked. No passwords or phone numbers were confirmed. [Reported]

## 2. Attack Techniques

- Due to flawed per-service access permission checks, a logged-in user could open other members' exam preparation materials. [Reported] ([Dailysecu (데일리시큐), AI learning platform QANDA hacked… personal data of 9,490 people leaked (2026.12.17)](https://www.dailysecu.com/news/articleView.html?idxno=210314))
- An internal inspection program used by staff and internal-only functions were reachable from outside, and there was an authentication bypass vulnerability allowing entry into accounts without a password check. 37 accounts were logged into directly. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210314))
- Admin functions remained on a discontinued personalized class site, and development and test servers were accessible without login. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210314))
- The additional leak came from an old copy of member data left on a development and test server. Its management program let outsiders create accounts. [Reported] ([Boannews, QANDA: data of 115,000 more people leaked (2026.12.24)](https://www.boannews.com/news/articleView.html?idxno=148230))
- An internal member management program had the same problem. [Reported] ([Boannews, QANDA: data of 115,000 more people leaked (2026.12.24)](https://www.boannews.com/news/articleView.html?idxno=148230))
- Where we looked: Dailysecu and Boannews reporting.

## 3. Prevention Checkpoints

- **Object-level authorization:** Check on the server, each time a material or record is opened, that the requester is its owner.
- **Internal tools and development servers:** Block inspection programs and development and test servers from outside and put authentication on them. Take down discontinued services, admin functions included.
- **Login tokens:** Expire exposed tokens immediately and keep token lifetimes short.
- **Copies on test servers:** Do not copy real member data to test servers. Block account creation in management programs.

## References

- Dailysecu, AI learning platform QANDA hacked… personal data of 9,490 people leaked, even AI tutor conversations exposed (2026.12.17): https://www.dailysecu.com/news/articleView.html?idxno=210314
- Boannews, QANDA: data of 115,000 more people leaked (2026.12.24): https://www.boannews.com/news/articleView.html?idxno=148230

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
