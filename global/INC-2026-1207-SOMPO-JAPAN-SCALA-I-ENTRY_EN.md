# [Incident Record] Sompo Japan (survey vendor Scala Communications i-entry, Japan)

> Summary: Up to about 27.57 million customer records possibly leaked. Malicious program on vendor web server, data pulled from shared DB.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-SOMPO-JAPAN-SCALA-I-ENTRY |
| Target | Sompo Japan (survey vendor Scala Communications i-entry, Japan) |
| Category | Overseas |
| Occurred | 12.4 |
| Disclosed | 12.07 |
| Type | Data leak |
| Damage | Up to about 27.57 million customer records possibly leaked |
| Cause | Malicious program on vendor web server, data pulled from shared DB |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Sompo Japan first reported on December 7 that Scala Communications, which runs the i-entry survey system, had been breached on December 4. Its second report on December 21 put the possible leak at up to about 27.57 million records. [Reported]
- Of these, 11.62 million hold name, contact details, birth date and policy number, and 9.7 million identify a person only when matched with the company's database. Up to 960,000 free-text survey answers may include health details. No leak of bank account, card or My Number data has been confirmed. [Reported]
- It is separate from the breach of the same vendor's inquiry system i-ask announced on October 7 (about 60,000 Sompo Japan records), the one that also hit Daiwa Securities (INC-2026-1005-DAIWA-SCALA). [Reported]

## 2. Attack Techniques

- Between about 3:28 am and 6:11 pm on December 4, the attacker planted a malicious program on the i-entry web server and extracted data from a database server shared by several clients. [Reported] ([ITmedia, Sompo Japan says up to 27.57 million records may have leaked, second breach at the same vendor (2026.12)](https://www.itmedia.co.jp/news/article/2612/21/2000004258/))
- Data was extracted from the environments of eight client companies including Sompo Japan. The article does not name the others. [Reported] ([ITmedia, Sompo Japan says up to 27.57 million records may have leaked, second breach at the same vendor (2026.12)](https://www.itmedia.co.jp/news/article/2612/21/2000004258/))
- How the attacker first got into the web server, and any vulnerability used, are undisclosed. [Reported] ([ITmedia, Sompo Japan says up to 27.57 million records may have leaked, second breach at the same vendor (2026.12)](https://www.itmedia.co.jp/news/article/2612/21/2000004258/))
- Where we looked: ITmedia, Mynavi TECH+.

## 3. Prevention Checkpoints

- **Vendor DB separation:** Require survey SaaS to separate databases and accounts per client, and check that one web server cannot read every client's data.
- **Retention:** Have the vendor delete answers and policy numbers once a survey ends, and obtain proof of deletion.
- **Vendor recheck:** After a vendor is breached, resume sending personal data only once its other services have been checked too.

## References

- ITmedia, Sompo Japan says up to 27.57 million records may have leaked, second breach at the same vendor (2026.12.21): https://www.itmedia.co.jp/news/article/2612/21/2000004258/
- Mynavi TECH+, second report on the breach at Sompo Japan's vendor (2026.12.23): https://news.mynavi.jp/techplus/article/20261223-5585905/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
