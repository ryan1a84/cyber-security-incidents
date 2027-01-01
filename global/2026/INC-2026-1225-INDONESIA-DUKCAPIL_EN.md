# [Incident Record] Dukcapil, Ministry of Home Affairs (civil registry, Indonesia)

> Summary: ID and family card services halted or limited across 514 offices; no sign of a leak. Ransomware on old local office servers; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-INDONESIA-DUKCAPIL |
| Target | Dukcapil, Ministry of Home Affairs (civil registry, Indonesia) |
| Category | Overseas |
| Occurred | 12.24 |
| Disclosed | 12.25 |
| Type | Ransomware |
| Damage | ID and family card services halted or limited across 514 offices; no sign of a leak |
| Cause | Ransomware on old local office servers; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Around 12.24: Old servers at local offices and some data center support servers were infected. Signs appeared in 13 areas. [Reported]
- 12.25: The ministry blocked access for offices nationwide to stop the spread. [Reported]
- 12.29 16:00: 489 of 514 offices were back. Early log analysis found no sign of a leak. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([BreachNews, Indonesia civil registry ransomware (2026.12.29)](https://breachnews.com/cyber-attacks/indonesia-civil-registry-ransomware-id-cards-birth-certificates/))
- Where we looked: BreachNews, Industry.co.id.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Find unsupported servers in local offices and disconnect them from the central network.
- **Containment:** Segment networks so one area can be cut alone. Here the whole country had to be blocked.

## References

- BreachNews, Indonesia civil registry ransomware (2026.12.29): https://breachnews.com/cyber-attacks/indonesia-civil-registry-ransomware-id-cards-birth-certificates/
- Industry.co.id, 446 of 514 Dukcapil offices restored (2026.12.29): https://www.industry.co.id/read/161390/server-dukcapil-kena-ransomware-446-dari-514-kantor-pulih-data-warga-belum-terindikasi-bocor

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
