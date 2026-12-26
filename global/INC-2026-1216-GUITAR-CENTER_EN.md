# [Incident Record] Guitar Center (musical instrument retail, USA)

> Summary: 4,372,397 people: card numbers, expiry dates, names, addresses, contacts. API key embedded in a legacy app and a flaw in a public legacy server exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-GUITAR-CENTER |
| Target | Guitar Center (musical instrument retail, USA) |
| Category | Overseas |
| Occurred | 11.27 |
| Disclosed | 12.16 |
| Type | Data leak |
| Damage | 4,372,397 people: card numbers, expiry dates, names, addresses, contacts |
| Cause | API key embedded in a legacy app and a flaw in a public legacy server exploited |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The e-commerce system was attacked on November 27, Black Friday, and card data from online orders dating back to 2015 was stolen. The company reported 4,372,397 people to Oregon on December 16. [Reported]
- Card security codes were not included, and about 87% of affected Iowa residents had only expired cards on file. [Reported]
- The company took the vulnerable proxy server and unused legacy components offline, rotated credentials, and notified the FBI and card brands. [Reported]

## 2. Attack Techniques

- An API key embedded in a legacy cloud application gave access to an internal search component. [Reported] ([The Record, Guitar Center says 4.3 million had payment card info stolen during Black Friday breach (2026.12)](https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach))
- A flaw in a publicly reachable legacy server was exploited to reach the internal e-commerce transaction database and move the data out. [Reported] ([The Record, Guitar Center says 4.3 million had payment card info stolen during Black Friday breach (2026.12)](https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach))
- The attackers also obtained the encryption key, which unlocked the stored card numbers. The vulnerability identifier is not public. [Reported] ([The Record, Guitar Center says 4.3 million had payment card info stolen during Black Friday breach (2026.12)](https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach))
- Where we looked: The Record, SecurityWeek.

## 3. Prevention Checkpoints

- **Retire legacy assets:** Find and shut unused cloud apps and proxy servers, and revoke API keys embedded in code.
- **Card data retention:** Set a retention limit, delete card numbers from completed orders, and use tokens instead.
- **Separate the keys:** Keep card encryption keys in a KMS or HSM apart from the transaction database and monitor decrypt calls.

## References

- The Record, Guitar Center says 4.3 million had payment card info stolen during Black Friday breach (2026.12.22): https://therecord.media/guitar-center-says-credit-cards-stolen-data-breach
- SecurityWeek, Guitar Center Data Breach Hits Nearly 4.4 Million People (2026.12.21): https://www.securityweek.com/guitar-center-data-breach-hits-nearly-4-4-million-people/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
