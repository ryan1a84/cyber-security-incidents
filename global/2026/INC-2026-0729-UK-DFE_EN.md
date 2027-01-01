# [Incident Record] UK Department for Education (DfE, UK)

> Summary: 607,000 contact records leaked from the DfE helpdesk and Turing Scheme portal; ExfilSquad extortion. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0729-UK-DFE |
| Target | UK Department for Education (DfE, UK) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.29 |
| Type | Data leak |
| Damage | 607,000 contact records from the helpdesk and Turing portal leaked |
| Cause | Breach of 2 public-facing portals; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The UK Department for Education confirmed that 2 portals—the helpdesk self-service portal and the overseas study support portal (Turing Scheme)—were breached [Official].
- ExfilSquad claimed to have taken more than 600,000 records and demanded a ransom. The department said the 607,000 figure is data rows, not people, and consists of customer-service contact details.
- The same group also claimed to have stolen about 135,000 records from the police legal database (PNLD) [Claimed].

## 2. Attack Techniques

- The helpdesk self-service portal and the Turing Scheme portal were affected, and the department said it quickly shut off access. [Official] ([The Record, UK Department for Education confirms data theft (2026.07)](https://therecord.media/united-kingdom-ransomware-education))
- Leaked items are customer-service contact details such as names, job titles and phone numbers of head teachers, university staff and civil servants. [Reported] ([ITPro, Head teacher data accessed in Department for Education cyber attack (2026.07)](https://itpro.com/security/data-breaches/head-teacher-data-accessed-in-department-for-education-cyber-attack))
- ExfilSquad demanded a ransom by threatening to publish the data, without encrypting systems. [Claimed] ([The Record, UK Department for Education confirms data theft (2026.07)](https://therecord.media/united-kingdom-ransomware-education))
- The intrusion method and vulnerability type are undisclosed. Where we looked: The Record, ITPro. [Reported] ([ITPro, Head teacher data accessed in Department for Education cyber attack (2026.07)](https://itpro.com/security/data-breaches/head-teacher-data-accessed-in-department-for-education-cyber-attack))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing admin accounts and externally exposed APIs of public portals and helpdesk systems.
- **Contact DB:** Set retention periods for contact details used to handle inquiries and delete them, and detect bulk queries.

## References

- The Record, UK Department for Education confirms data theft (2026.7.30): https://therecord.media/united-kingdom-ransomware-education
- ITPro, UK Department for Education cyber attack (2026.7.30): https://itpro.com/security/data-breaches/head-teacher-data-accessed-in-department-for-education-cyber-attack

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
