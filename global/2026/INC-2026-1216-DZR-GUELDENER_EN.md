# [Incident Record] Dr. Güldener Group (DZR, ABZ, AÄA; medical billing, Germany)

> Summary: About 730,000 patient invoices, about 6,600 practices. Unauthorized access to a shared practice portal, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-DZR-GUELDENER |
| Target | Dr. Güldener Group (DZR, ABZ, AÄA; medical billing, Germany) |
| Category | Overseas |
| Occurred | 12.10 detected |
| Disclosed | 12.16 |
| Type | Data leak |
| Damage | About 730,000 patient invoices, about 6,600 practices |
| Cause | Unauthorized access to a shared practice portal, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Data were taken from a practice portal shared by three Dr. Güldener Group firms (DZR, ABZ, AÄA) that bill patients for dentists, doctors and pharmacies. It was found on Dec 10. [Official]
- About 730,000 invoices and about 6,600 client practices are affected, with names, addresses, birth dates and billed services. Bank data were not taken, it says. [Official]
- No publication or misuse has been seen so far. [Official]

## 2. Attack Techniques

- Outsiders accessed the portal shared by the companies and retrieved data. [Official] ([AÄA, Wichtige Information (incident FAQ) (2026.12)](https://www.apotheken-aerzte.de/wichtige-information))
- The intrusion method and vulnerability type are undisclosed. [Official] ([AÄA, Wichtige Information (incident FAQ) (2026.12)](https://www.apotheken-aerzte.de/wichtige-information))
- Where we looked: AÄA notice, BornCity.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, start with alerts on bulk queries and downloads from customer databases and reissue of external accounts and sessions.
- **Separate sensitive data:** Keep health-related fields encrypted in a separate store and review access logs daily.
- **Split shared portals:** When several firms share one portal, split rights and storage by company so one break-in does not open everything.

## References

- AÄA, Wichtige Information (incident FAQ) (2026.12): https://www.apotheken-aerzte.de/wichtige-information
- BornCity, Sicherheits-News Sammelbeitrag (2026.12.16): https://borncity.com/blog/2026/12/16/sicherheits-news-zum-16-12-2026-roller-amex-etc/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
