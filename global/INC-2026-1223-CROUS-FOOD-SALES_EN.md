# [Incident Record] Crous (student services, online food sales, France)

> Summary: 32,000 users: names, emails, national student numbers, order summaries. Unauthorized access to the online food sales service; accounts apparently abused.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-CROUS-FOOD-SALES |
| Target | Crous (student services, online food sales, France) |
| Category | Overseas |
| Occurred | detected 12.22 |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | 32,000 users: names, emails, national student numbers, order summaries |
| Cause | Unauthorized access to the online food sales service; accounts apparently abused |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.22: The parent body Cnous detected the intrusion. [Reported]
- 12.23: It was disclosed and the service paused. No bank data was involved. [Reported]
- No link to the March leak from the booking platform (774,000 people) is established. [Reported]

## 2. Attack Techniques

- The accounts and IPs used to read the data were blocked and credentials revoked. [Reported] ([Cyberattaque.org, Crous data of 32,000 stolen (French) (2026.12.29)](https://www.cyberattaque.org/cyberattaque-contre-les-crous-les-donnees-de-32-000-etudiants-derobees/))
- The response suggests valid accounts were used. The agency has not disclosed the method. [Inferred] ([Cyberattaque.org, Crous data of 32,000 stolen (French) (2026.12.29)](https://www.cyberattaque.org/cyberattaque-contre-les-crous-les-donnees-de-32-000-etudiants-derobees/))
- Where we looked: Cyberattaque.org. The Cnous statement itself was not read.

## 3. Prevention Checkpoints

- **Lookup accounts:** Cap daily lookups for each account that can read receipts. (based on inferred path)
- **Student numbers:** Leave student numbers off receipts.

## References

- Cyberattaque.org, Crous data of 32,000 stolen (French) (2026.12.29): https://www.cyberattaque.org/cyberattaque-contre-les-crous-les-donnees-de-32-000-etudiants-derobees/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
