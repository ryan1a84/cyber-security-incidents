# [Incident Record] Prato city website (Italy)

> Summary: City website briefly unreachable, restored the same day, no data loss. DDoS attack with a flood of simultaneous requests.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-PRATO-DDOS |
| Target | Prato city website (Italy) |
| Category | Overseas |
| Occurred | 12.24 |
| Disclosed | 12.24 |
| Type | Service disruption |
| Damage | City website briefly unreachable, restored the same day, no data loss |
| Cause | DDoS attack with a flood of simultaneous requests |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Availability |
| ATT&CK Initial Access | T1498 Network Denial of Service |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- 12.24: A DDoS attack briefly took the city website down. CSIRT Italia of the national cybersecurity agency alerted the city. [Reported]
- The city said the attack did not aim to steal or damage data. [Reported]

## 2. Attack Techniques

- A flood of simultaneous requests blocked access to the domain. The attacker was not named. [Reported] ([ANSA, Attacco hacker oscura temporaneamente il sito del Comune di Prato (2026.12.24)](https://www.ansa.it/toscana/notizie/2026/12/24/attacco-hacker-oscura-temporaneamente-il-sito-del-comune-di-prato_d50af1b1-517e-4231-86c9-0812599b1a5b.html))
- Where we looked: ANSA, Firenze Post (headline).

## 3. Prevention Checkpoints

- **Traffic filters:** Keep a CDN or DDoS protection in front and prepare filter rules in advance.
- **Fallback channel:** Choose another channel for public notices when the website is down.

## References

- ANSA, Attacco hacker oscura temporaneamente il sito del Comune di Prato (2026.12.24): https://www.ansa.it/toscana/notizie/2026/12/24/attacco-hacker-oscura-temporaneamente-il-sito-del-comune-di-prato_d50af1b1-517e-4231-86c9-0812599b1a5b.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
