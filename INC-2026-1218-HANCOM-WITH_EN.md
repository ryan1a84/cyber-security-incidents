# [Incident Record] Hancom WITH (한컴위드) (homepage and unused email backup server)

> Summary: 25,903 records (25,072 people notified): name, contacts, company, address, etc. Unlawful access to an unused email backup server and the homepage server; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-HANCOM-WITH |
| Target | Hancom WITH (한컴위드) (homepage and unused email backup server) |
| Category | Domestic |
| Occurred | 11.25–12.8 |
| Disclosed | 12.18 |
| Type | Homepage and backup server breach |
| Damage | 25,903 records (25,072 people notified): name, contacts, company, address, etc. |
| Cause | Unlawful access to an unused email backup server and the homepage server; method undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-20 |

## 1. Incident Overview

- 11.25–27: An attacker unlawfully accessed an unused external email backup server and took backup data of some mail accounts. [Reported]
- 11.26–12.8: The homepage server was also unlawfully accessed, and 158 records of personal data from product inquiries leaked. [Reported]
- 12.10: The company confirmed the leak. The first check of the backup server found 831 records; further analysis raised the total to 25,903. [Reported]
- 12.18 around 20:19: It sent individual notification emails and said 25,072 people had been confirmed so far. Why the record and person counts differ was not explained. [Reported]
- Items are name, date of birth, gender, mobile, landline, email, company name, department, position and address, varying by person. It also posted a website notice for victims it could not reach. [Reported]

## 2. Attack Techniques

- The attack method, exploited vulnerability, and whether the homepage and backup server intrusions are linked were not disclosed. The company said it blocked the attack path and isolated the servers. [Reported] ([Dailysecu, Hancom WITH hacked, 25,903 personal data records leaked… homepage and email backup servers breached (2026.12.19)](https://www.dailysecu.com/news/articleView.html?idxno=210358))
- Most of the damage came from old mail on the unused email backup server (the homepage accounted for 158 records). [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210358))
- As a supplier of PKI, encryption and authentication products, leaked customer contact details could be used in impersonation emails. [Inferred]
- Where we looked: Dailysecu report, web search (no further disclosure).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Put unused servers and old backups on the asset list, and dispose of them or cut external access.
- **Mail backups:** Store mail backups encrypted and set a retention period.
- **Customer impersonation:** Warn security product customers about emails and calls impersonating Hancom WITH and about update files of unclear origin.

## References

- Dailysecu, Hancom WITH hacked, 25,903 personal data records leaked… homepage and email backup servers breached (2026.12.19): https://www.dailysecu.com/news/articleView.html?idxno=210358

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
