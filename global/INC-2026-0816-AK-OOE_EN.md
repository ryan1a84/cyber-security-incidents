# [Incident Record] Chamber of Labour Upper Austria AK OÖ (Austria)

> Summary: Systems of AK OÖ, a body with compulsory membership for workers, were breached. The leak scope could not be determined because traces were deleted, so all members were notified.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0816-AK-OOE |
| Target | Chamber of Labour Upper Austria AK OÖ (Austria) |
| Category | Overseas |
| Occurred | 8.10 |
| Disclosed | 8.16 |
| Type | Data leak |
| Damage | Member data may have been accessed, scope cannot be determined |
| Cause | Illegal access to part of the IT systems; attacker deleted traces |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- AK Upper Austria announced on August 16 that it had been attacked by cybercriminals on August 10 [Official].
- Because the attacker deleted traces and the leak scope could not be determined, it assumed member data was affected and notified members by post under GDPR Article 34 [Official].
- Comparitech counted this as a The Gentlemen ransomware victim, with up to 270,000 people possibly affected [Reported].

## 2. Attack Techniques

- An unidentified attacker accessed part of the IT systems and also reached data. [Official] ([AK Oberösterreich, Cyberattack notice to members (2026.8)](https://ooe.arbeiterkammer.at/service/presse/Cyberangriff-auf-die-AK-Oberoesterreich.html))
- AK filed a police complaint, reported to the data protection authority, and moved its entire IT infrastructure into an isolated environment. [Official] ([AK Oberösterreich, Cyberattack notice to members (2026.8)](https://ooe.arbeiterkammer.at/service/presse/Cyberangriff-auf-die-AK-Oberoesterreich.html))
- Comparitech classified it as the work of The Gentlemen. [Reported] ([Comparitech, August 2026 ransomware roundup (2026.8)](https://www.comparitech.com/news/ransomware-roundup-august-2026/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: AK OÖ notice, Comparitech August ransomware roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Public-type bodies holding member DBs should check external access devices, admin accounts and where logs are kept (somewhere attackers cannot delete them).
- **Reduce damage:** Ship logs in real time to separate storage so the leak scope can be determined even if traces are deleted.

## References

- AK Oberösterreich, Cyberattack on AK Upper Austria: Current information for our members (2026.8.16): https://ooe.arbeiterkammer.at/service/presse/Cyberangriff-auf-die-AK-Oberoesterreich.html
- Comparitech, Ransomware roundup: August 2026 (2026.8 tally): https://www.comparitech.com/news/ransomware-roundup-august-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
