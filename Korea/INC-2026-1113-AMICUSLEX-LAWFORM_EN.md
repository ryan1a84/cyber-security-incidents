# [Incident Record] Amicus Lex (아미쿠스렉스) (Lawform (로폼))

> Summary: Names, phone numbers and emails of 20,028 users. External hacking; intrusion path undisclosed (overseas IPs blocked).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1113-AMICUSLEX-LAWFORM |
| Target | Amicus Lex (Lawform) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.13 |
| Type | External hacking (path undisclosed) |
| Damage | Names, phone numbers and emails of 20,028 users |
| Cause | External hacking; intrusion path undisclosed (overseas IPs blocked) |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.11: At around 8:30 a.m., Amicus Lex detected signs of external hacking on its own system. [Reported]
- 11.12: The Korea Institute of Startup & Entrepreneurship Development (창업진흥원) was informed of the incident. [Official]
- 11.13: The company individually notified 20,028 users (including 818 participants of the 2nd 'Startup for Everyone' (모두의 창업) program) of the leak of names, phone numbers and emails. [Reported]
- 11.15: The Ministry of SMEs and Startups (중소벤처기업부) announced the incident and announced a review of canceling the supplier's selection and restricting its participation, as well as emergency inspections of the remaining 49 suppliers. [Official]

## 2. Attack Techniques

- The intrusion path and method were not disclosed, and the company took security measures such as blocking access from overseas IPs. [Reported] ([Byline Network (바이라인네트워크), Startup for Everyone participants' data leaked again via hack of AI supplier 'Lawform' (2026.11.16)](https://byline.network/2026/11/16-748/))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Byline Network; web search (Amicus Lex Lawform hacking)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the authentication and query permissions of the web/API and admin accounts that reach the member DB, and the records of access from overseas IPs.
- **Cause undisclosed:** Destroy government support program participants' information after the program ends, and make security inspection results a requirement when selecting suppliers.

## References

- Byline Network, Startup for Everyone participants' data leaked again via hack of AI supplier 'Lawform' (2026.11.16): https://byline.network/2026/11/16-748/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
