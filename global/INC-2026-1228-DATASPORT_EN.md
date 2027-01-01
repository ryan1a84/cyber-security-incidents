# [Incident Record] Datasport (sports event registration and timing, Switzerland)

> Summary: Over 1 million athlete profiles and about 100,000 registrations; some IBANs. Breach of the registration platform and athlete database; details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-DATASPORT |
| Target | Datasport (sports event registration and timing, Switzerland) |
| Category | Overseas |
| Occurred | 12.28 |
| Disclosed | 12.28 |
| Type | Data leak |
| Damage | Over 1 million athlete profiles and about 100,000 registrations; some IBANs |
| Cause | Breach of the registration platform and athlete database; details undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- Morning of 12.28: The registration platform and the myDS athlete database were attacked. It was disclosed that night. [Official]
- Names, addresses, birth dates, emails and phones leaked. Card and login data did not. [Official]
- It was also attacked in January 2024 and replaced systems, yet was breached again. [Official]

## 2. Attack Techniques

- The company says only that it closed the gap. The flaw type is undisclosed. [Official] ([Datasport, cyberattack notice (German) (2026.12.31)](https://datasport.com/de/cyberangriff))
- Where we looked: Datasport notice, Nau.ch.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Test whether the organizer view can read other events' registrants.
- **Retention:** Delete bank and contact data after the refund period of past events.

## References

- Datasport, cyberattack notice (German) (2026.12.31): https://datasport.com/de/cyberangriff
- Nau.ch, over a million Datasport records stolen (German) (2026.12.29): https://www.nau.ch/news/schweiz/hacker-stehlen-uber-eine-million-daten-bei-datasport-67219867

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
