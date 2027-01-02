# [Incident Record] Vail Resorts (42 ski resorts, USA)

> Summary: 8.9 million emails with names, contacts, birth dates and pass purchases; staff pay data. Unauthorized access to part of the network; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-VAIL-RESORTS |
| Target | Vail Resorts (42 ski resorts, USA) |
| Category | Overseas |
| Occurred | 12.1 (estimated) |
| Disclosed | 12.16 |
| Type | Data leak |
| Damage | 8.9 million emails with names, contacts, birth dates and pass purchases; staff pay data |
| Cause | Unauthorized access to part of the network; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.2: The extortion gang Inception listed it, claiming 270GB. It published the data on 12.6. [Reported]
- 12.16: An internal email admitting access to part of its systems was reported. [Reported]
- 12.30–12.31: Have I Been Pwned verified 8.9 million emails. The company has made no public statement. [Reported]

## 2. Attack Techniques

- Inception has phished SSO accounts at many firms since late November. Whether Vail was entered this way is unconfirmed. [Reported] ([BleepingComputer, Vail Resorts data breach exposed personal info of 8.9 million guests (2026.12.31)](https://www.bleepingcomputer.com/news/security/vail-resorts-data-breach-exposed-personal-info-of-89-million-guests/))
- Where we looked: BleepingComputer, SnowBrains.

## 3. Prevention Checkpoints

- **SSO accounts:** Move to phishing-resistant passkeys and verify new device enrolment in person or by video. (based on inferred path)
- **Customer data:** Delete fields not needed for business, such as survey answers and estimated income.

## References

- BleepingComputer, Vail Resorts data breach exposed personal info of 8.9 million guests (2026.12.31): https://www.bleepingcomputer.com/news/security/vail-resorts-data-breach-exposed-personal-info-of-89-million-guests/
- SnowBrains, Vail Resorts Confirms Hackers Got Into Its Systems (2026.12.31): https://snowbrains.com/vail-resorts-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
