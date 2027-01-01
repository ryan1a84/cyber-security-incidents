# [Incident Record] BK Japan (Burger King Japan, Japan)

> Summary: 11.18 million Burger King Japan app member records leaked, data released online. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1015-BURGER-KING-JAPAN |
| Target | BK Japan (Burger King Japan, Japan) |
| Category | Overseas |
| Occurred | 10.2 |
| Disclosed | 10.15 |
| Type | Data leak |
| Damage | 11.18 million app member records leaked, data released online |
| Cause | Unauthorized access to the app member information management server, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Burger King Japan disclosed a breach of its app member information server in a press release on October 15 [Official].
- Unauthorized access on October 2–7 leaked 11.18 million records of names, dates of birth, gender, email addresses, phone numbers and order history, and the data was later leaked online [Reported].
- The company said card numbers were not stored on that server and there were no traces of access to login information [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- Beyond saying the official app member information management server was accessed, the company did not disclose the intrusion method, and is investigating with outside experts. [Reported] ([BleepingComputer, Burger King Japan data breach exposes 11 million customer records (2026.10.16)](https://bleepingcomputer.com/news/security/burger-king-japan-data-breach-exposes-11-million-customer-records))
- Where we looked: BleepingComputer report citing the company's press release.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check the API and admin access paths into the app member information server and reduce external exposure.
- **Catching it earlier:** Set alerts on bulk lookups and exports from the member DB to shorten access that lasted six days.

## References

- BleepingComputer, Burger King Japan data breach exposes 11 million customer records (2026.10.16): https://bleepingcomputer.com/news/security/burger-king-japan-data-breach-exposes-11-million-customer-records

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
