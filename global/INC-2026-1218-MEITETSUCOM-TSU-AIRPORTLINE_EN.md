# [Incident Record] Meitetsu Com (transport booking vendor, Tsu Airport Line etc., Japan)

> Summary: Up to 317,512 airport ferry bookings possibly leaked; web booking suspended. Suspected unauthorized access to the vendor's booking server, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-MEITETSUCOM-TSU-AIRPORTLINE |
| Target | Meitetsu Com (transport booking vendor, Tsu Airport Line etc., Japan) |
| Category | Overseas |
| Occurred | 12.16 detected |
| Disclosed | 12.18 |
| Type | Supply chain |
| Damage | Up to 317,512 airport ferry bookings possibly leaked; web booking suspended |
| Cause | Suspected unauthorized access to the vendor's booking server, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Tsu Airport Line, which runs ferries to Chubu airport, announced on December 18 that a third party had likely accessed servers of Meitetsu Com, its booking and ticketing vendor. [Official]
- Up to 317,512 bookings with names, birth dates, phone numbers and emails are under review, and the number actually leaked is not confirmed. Card data and passwords are not included. [Official]
- Meitetsu Com said on December 21 that names and phone numbers of users of its taxi dispatch system and Tip@s service may also have leaked. It confirmed the incident on December 16, isolated the servers and stopped the services. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([Tsu Airport Line notice (2026.12)](https://tsu-airportline.co.jp/15737/))
- Where we looked: Tsu Airport Line notice, Meitetsu Com notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Transport firms using the same vendor should first confirm which server holds their booking data.
- **Delete past bookings:** Contract for deletion of birth dates and contacts once travel and settlement are done.

## References

- Tsu Airport Line notice (2026.12.18): https://tsu-airportline.co.jp/15737/
- Meitetsu Com notice (2026.12.21): https://www.meitetsucom.co.jp/?p=2617

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
