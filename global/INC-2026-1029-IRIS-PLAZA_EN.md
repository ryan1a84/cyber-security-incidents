# [Incident Record] Iris Ohyama (online store Iris Plaza, Japan)

> Summary: Up to about 8.75 million members and guests, passwords included. Malicious files planted through a flaw in the review function.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1029-IRIS-PLAZA |
| Target | Iris Ohyama (online store Iris Plaza, Japan) |
| Category | Overseas |
| Occurred | 10.28 detected |
| Disclosed | 10.29 |
| Type | Data leak |
| Damage | Up to about 8.75 million members and guests, passwords included |
| Cause | Malicious files planted through a flaw in the review function |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Iris Plaza first announced on October 29 that it had confirmed unauthorized access to its online store and suspended the site. [Official]
- The scope grew from about 7.7 million in the internal review to up to about 8.75 million after outside forensics: up to 5,844,429 members including former ones, up to 2,903,544 guest buyers and campaign entrants, and up to 4,579 people who sent inquiries to Uni-Dee. [Reported]
- For members, names, addresses, phone numbers, emails, gender, birth dates and passwords may have leaked. [Reported]

## 2. Attack Techniques

- The attacker used a vulnerability in the store's review posting function to plant malicious files. [Reported] ([Security NEXT, Iris Plaza breach may have exposed up to about 8.75 million people (2026.12)](https://www.security-next.com/194687))
- On October 28 the company found a suspicious file on an external cloud service, cut the access route and stopped related systems. [Reported] ([Security NEXT, Iris Plaza breach may have exposed up to about 8.75 million people (2026.12)](https://www.security-next.com/194687))
- Where we looked: Security NEXT, Iris Ohyama notice, Netshop Tantosha Forum (headline).

## 3. Prevention Checkpoints

- **Review uploads:** Check both extension and real file type of review attachments and store them where nothing can execute.
- **File change alerts:** Alert at once when a new executable file appears on web servers or cloud storage.
- **Former and guest data:** Delete former member and campaign data once its purpose ends to limit exposure.

## References

- Security NEXT, Iris Plaza breach may have exposed up to about 8.75 million people (2026.12.24): https://www.security-next.com/194687
- Iris Ohyama, notice on suspension of the Iris Plaza store (2026.10.29): https://www.irisohyama.co.jp/news/2026/?date=1029
- Netshop Tantosha Forum, Iris Plaza store suspended after breach, about 7.7 million records possibly leaked (2026.11.09): https://netshop.impress.co.jp/n/2026/11/09/17001

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
