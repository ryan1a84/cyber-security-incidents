# [Incident Record] Fancl (Fancl Online, separate from the October incident, Japan)

> Summary: Names, addresses, birth dates and contacts of 670,712 members. Unauthorized access to online store exposed member data, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-FANCL-ONLINE |
| Target | Fancl (Fancl Online, separate from the October incident, Japan) |
| Category | Overseas |
| Occurred | 12.15-12.16 |
| Disclosed | 12.21 |
| Type | Data leak |
| Damage | Names, addresses, birth dates and contacts of 670,712 members |
| Cause | Unauthorized access to online store exposed member data, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 15 and 16 a third party accessed Fancl Online and viewed the names, addresses, phone numbers, birth dates, genders, emails and customer numbers of 670,712 members. [Reported]
- The company learned of it on the 17th, blocked access and reported to the Personal Information Protection Commission. Member data from the same store had also leaked in October. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Security NEXT, Personal data leaked from Fancl online store (2026.12)](https://www.security-next.com/194539))
- Where we looked: Security NEXT, ITmedia, Business+IT.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Once the cause is known, recheck member lookup functions left after the October incident.
- **Recheck after recovery:** Before reopening a recovered service, have an outside party confirm no other path remains.

## References

- Security NEXT, Personal data leaked from Fancl online store (2026.12.24): https://www.security-next.com/194539

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
