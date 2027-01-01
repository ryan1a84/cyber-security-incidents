# [Incident Record] Olympique de Marseille (France)

> Summary: Attack attempt confirmed; sale of a 400,000-person DB is claimed. Cyberattack, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0224-OLYMPIQUE-MARSEILLE |
| Target | Olympique de Marseille (France) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.24 |
| Type | Data leak |
| Damage | Attack attempt confirmed; sale of a 400,000-person DB is claimed |
| Cause | Cyberattack, intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- French professional football club Olympique de Marseille confirmed it was targeted by an 'attempted cyberattack' but quickly brought it under control [Official]. The attacker claimed to be selling a DB of about 400,000 merchandise shop customers and members and about 2,050 Drupal accounts, and the club reported to the CNIL [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- On February 23 (Mon), the attacker posted a sample on a hacking forum and claimed to have a DB of about 400,000 people with names, addresses, order history, emails, and mobile numbers, plus about 2,050 Drupal CMS accounts. [Claimed] ([BleepingComputer, Olympique Marseille confirms 'attempted' cyberattack after data leak (2026.2)](https://www.bleepingcomputer.com/news/security/olympique-marseille-football-club-confirms-cyberattack-after-data-leak/))
- The next day the club said it 'was the target of an attempted cyberattack and the situation was quickly brought under control', and that bank details and passwords were not leaked. [Official] ([BleepingComputer, Olympique Marseille confirms 'attempted' cyberattack after data leak (2026.2)](https://www.bleepingcomputer.com/news/security/olympique-marseille-football-club-confirms-cyberattack-after-data-leak/))
- It is investigating the scope, has reported to the CNIL and filed a complaint, and urged fans to be wary of phishing. [Official] ([BleepingComputer, Olympique Marseille confirms 'attempted' cyberattack after data leak (2026.2)](https://www.bleepingcomputer.com/news/security/olympique-marseille-football-club-confirms-cyberattack-after-data-leak/))
- Where we looked: BleepingComputer (citing the club's statement).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the Drupal CMS and shop admin accounts and plugin patch status.
- **Fan data:** Separate the shop and membership DB from the CMS server and block external access to admin screens.

## References

- BleepingComputer, Olympique Marseille confirms 'attempted' cyberattack after data leak (2026.2): https://www.bleepingcomputer.com/news/security/olympique-marseille-football-club-confirms-cyberattack-after-data-leak/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
