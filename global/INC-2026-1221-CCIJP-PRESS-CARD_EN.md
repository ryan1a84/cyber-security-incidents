# [Incident Record] CCIJP (press card commission, France)

> Summary: Personal data of about 157,000 press professionals. Cyberattack, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-CCIJP-PRESS-CARD |
| Target | CCIJP (press card commission, France) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.21 |
| Type | Data leak |
| Damage | Personal data of about 157,000 press professionals |
| Cause | Cyberattack, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- CCIJP, which issues French press cards, was attacked, affecting nearly 157,000 press professionals. [Reported]
- It is separate from the breach of subscription manager Opper reported at the same time. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Europe 1 (AFP), report on subscriber data of about 40 French media stolen via a vendor (2026.12)](https://www.europe1.fr/node/1263314))
- Where we looked: Europe 1 (AFP).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, start with alerts on bulk queries and downloads from customer databases and reissue of external accounts and sessions.
- **Journalist safety:** Leaked home addresses can expose reporters to threats, so encrypt them separately and warn high-risk people first.
- **Delete old data:** Set a retention limit and automatically delete records of closed accounts and ended contracts.

## References

- Europe 1 (AFP), report on subscriber data of about 40 French media stolen via a vendor (2026.12.23): https://www.europe1.fr/node/1263314

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
