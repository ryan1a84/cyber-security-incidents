# [Incident Record] Castell-Platja d'Aro (appointment system, Spain)

> Summary: Names, contacts and appointment details since May 2023 may have been viewed; scale undisclosed. Flaw allowing viewing and copying in the booking system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-PLATJA-DARO |
| Target | Castell-Platja d'Aro (appointment system, Spain) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.21 |
| Type | Web vulnerability |
| Damage | Names, contacts and appointment details since May 2023 may have been viewed; scale undisclosed |
| Cause | Flaw allowing viewing and copying in the booking system |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.18: The council found the problem and fixed it the same day. It posted a notice on 12.21. [Official]
- Bookings for the resident register, social aid, ID renewal and business matters are covered. The Catalan data authority was told and people were emailed. [Official]

## 2. Attack Techniques

- A flaw in the booking pages let others' data be viewed and copied. [Official] ([Castell-Platja d'Aro, digital security incident notice (2026.12.21)](https://ciutada.platjadaro.com/incident-de-seguretat-digital-%c2%b7-desembre-de-2026/))
- Where we looked: City notice, El Gerió Digital.

## 3. Prevention Checkpoints

- **Booking systems:** Test whether changing the booking number shows someone else's record.
- **Retention:** Delete past bookings within months. Here three and a half years remained.

## References

- Castell-Platja d'Aro, digital security incident notice (2026.12.21): https://ciutada.platjadaro.com/incident-de-seguretat-digital-%c2%b7-desembre-de-2026/
- El Gerió Digital, attack on Platja d'Aro booking system (2026.12.22): https://www.gerio.cat/noticia/1771953/ciberatac-al-sistema-de-cita-previa-a-l-ajuntament-de-platja-d-aro

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
