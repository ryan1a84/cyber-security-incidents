# [Incident Record] AG Insurance (Belgium)

> Summary: Possible leak of customer data (some bank accounts and national register numbers). Incident in auxiliary cloud systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1208-AG-INSURANCE |
| Target | AG Insurance (Belgium) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.8 |
| Type | Data leak |
| Damage | Possible leak of customer data (some bank accounts and national register numbers) |
| Cause | Incident in auxiliary cloud systems; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Belgian insurer AG said several auxiliary cloud systems in its IT environment were attacked and copies of customer data may have leaked [Official].
- The data is mainly names, addresses and emails, and for some customers may also include bank account numbers or national register numbers [Official]. Services are operating normally.

## 2. Attack Techniques

- The company said only that it quickly identified and contained the incident. [Official] ([AG Insurance, Cyberincident bij AG: incident onder controle, dienstverlening verloopt normaal (2026.12)](https://newsroom.ag.be/cyberincident-bij-ag-incident-onder-controle-dienstverlening-verloopt-normaal))
- The intrusion method and vulnerability type are undisclosed. Where we looked: AG newsroom, security media search. [Official] ([AG Insurance, Cyberincident bij AG: incident onder controle, dienstverlening verloopt normaal (2026.12)](https://newsroom.ag.be/cyberincident-bij-ag-incident-onder-controle-dienstverlening-verloopt-normaal))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check the list of customer data replicated to auxiliary cloud systems and the accounts with access.
- **Data copies:** Do not replicate identification numbers such as national register numbers to support clouds.

## References

- AG Insurance, Cyberincident bij AG: incident onder controle, dienstverlening verloopt normaal (2026.12.8): https://newsroom.ag.be/cyberincident-bij-ag-incident-onder-controle-dienstverlening-verloopt-normaal

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
