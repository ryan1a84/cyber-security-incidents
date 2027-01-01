# [Incident Record] Avant (online lending, USA)

> Summary: 10.98 million people, SSNs, ID documents and bank account numbers. Data accessed with an external vendor's credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-AVANT |
| Target | Avant (online lending, USA) |
| Category | Overseas |
| Occurred | 4.8 |
| Disclosed | 12.11 |
| Type | Data leak |
| Damage | 10.98 million people, SSNs, ID documents and bank account numbers |
| Cause | Data accessed with an external vendor's credentials |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US online lender Avant reported a leak of information on about 11 million people to state governments [Official]. It is one of the largest leaks of 2026.
- Access continued from April, but the first signs surfaced only at the end of October [Reported].

## 2. Attack Techniques

- From April 8 the attacker accessed data stored by Avant using an external vendor's credentials. How the credentials were stolen is undisclosed. [Official] ([SecurityWeek, Avant Data Breach Impacts Close to 11 Million People (2026.12)](https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/))
- According to the filing with the Oregon Department of Justice, 10,986,148 people were affected (about 1.2 million in Texas); data may include name, date of birth, SSN, contact details, ID documents, bank account and routing numbers, and for some, Avant credit card information also leaked. [Official] ([SecurityWeek, Avant Data Breach Impacts Close to 11 Million People (2026.12)](https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/))
- The first signs of the intrusion surfaced on October 27. [Reported] ([SecurityWeek, Avant Data Breach Impacts Close to 11 Million People (2026.12)](https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/))
- The N0n extortion group posted Avant on its leak site on December 2 and claimed it published the data after the ransom was refused. [Claimed] ([SecurityWeek, Avant Data Breach Impacts Close to 11 Million People (2026.12)](https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/))

## 3. Prevention Checkpoints

- **Vendor accounts:** Apply MFA and access IP restrictions to vendor accounts and limit the data they can query to their scope of work.
- **Long dwell time:** Detect off-hours and bulk queries from vendor accounts to prevent dwell times of more than half a year.
- **High-risk items:** Encrypt SSNs and bank account numbers separately and require additional approval for bulk queries.

## References

- SecurityWeek, Avant Data Breach Impacts Close to 11 Million People (2026.12.11): https://www.securityweek.com/avant-data-breach-impacts-close-to-11-million-people/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
