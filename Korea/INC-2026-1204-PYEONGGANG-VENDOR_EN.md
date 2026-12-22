# [Incident Record] Pyeonggang Cheil Church (평강제일교회) (membership/offering system outsourced processor)

> Summary: Membership records of 4,788 congregants; resident registration number hashes for 8 people. Outsourced processor's email account taken over, then its work document repository copied.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-PYEONGGANG-VENDOR |
| Target | Pyeonggang Cheil Church (membership/offering system outsourced processor) |
| Category | Domestic |
| Occurred | 10.4 |
| Disclosed | 12.4 |
| Type | Outsourced processor account takeover |
| Damage | Membership records of 4,788 congregants; resident registration number hashes for 8 people |
| Cause | Outsourced processor's email account taken over, then its work document repository copied |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.4: An outside attacker took over the email account of the outsourced processor managing the membership/offering system, and on 10.6 copied the processor's work document repository. [Reported]
- 10.8: The outsourced processor confirmed the breach, cut the connection and notified the church, and on 10.9 reported to KISA and the PIPC. [Reported]
- 12.4: The church announced the leak on its website. It affects 4,788 people: membership data such as names for 3,398, mobile numbers etc. for 42, and only membership numbers for 1,348, including hash codes related to resident registration numbers for 8 people. The processor's name was not disclosed. [Reported]
- 12.6: It corrected the number of people whose offering records were leaked from 10 to 20. It said bank account numbers, card numbers and passwords were not among the leaked items. [Reported]

## 2. Attack Techniques

- The attacker took over the outsourced processor's email account and then copied its work document repository; there were no traces of outsiders accessing the church's membership/offering system DB. [Reported] ([Dailysecu (데일리시큐), Pyeonggang Cheil Church leaks personal data of 4,788 congregants through hacking of outsourced processor (2026.12.6)](https://www.dailysecu.com/news/articleView.html?idxno=210006))
- The leak came not from the production DB but from work documents containing congregant data that the processor kept separately during development and maintenance. [Reported] ([Dailysecu, Pyeonggang Cheil Church leaks personal data of 4,788 congregants through hacking of outsourced processor (2026.12.6)](https://www.dailysecu.com/news/articleView.html?idxno=210006))

## 3. Prevention Checkpoints

- **Outsourced processor accounts:** Make two-step authentication on the maintenance vendor's email and document repository accounts a contract requirement and check compliance.
- **Work documents:** Require congregant data downloaded for development/maintenance to be deleted as soon as the work is done, and use pseudonymized data instead of real data.
- **Notification:** On receiving notice from an outsourced processor, notify data subjects within the legal deadline rather than taking two months.

## References

- Dailysecu, Pyeonggang Cheil Church leaks personal data of 4,788 congregants through hacking of outsourced processor (2026.12.6): https://www.dailysecu.com/news/articleView.html?idxno=210006

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
