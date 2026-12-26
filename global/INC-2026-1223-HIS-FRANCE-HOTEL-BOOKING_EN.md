# [Incident Record] H.I.S. International Tours France (hotel booking system, France)

> Summary: Up to about 560,000 booking records possibly exposed; some servers encrypted. Unauthorized access to vendor-run booking servers, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-HIS-FRANCE-HOTEL-BOOKING |
| Target | H.I.S. International Tours France (hotel booking system, France) |
| Category | Overseas |
| Occurred | 12.12 detected |
| Disclosed | 12.23 |
| Type | Ransomware |
| Damage | Up to about 560,000 booking records possibly exposed; some servers encrypted |
| Cause | Unauthorized access to vendor-run booking servers, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 12 the outside company that builds and runs the system detected unauthorized access to some servers, told HIS France and shut the system down. All servers were cut off from outside access by December 14. [Official]
- Data on some servers was encrypted. Up to about 560,000 records with name in Latin letters, gender, age and hotel requests may have leaked, but no leak has been confirmed. [Official]
- The system holds no email, address, phone, card or passport data. HIS cut its links to internal systems and says it found no sign of intrusion there. [Official]

## 2. Attack Techniques

- The attacker got into some vendor-run servers and data there was encrypted. The notice does not use the word ransomware. [Official] ([H.I.S., notice on unauthorized access to the European hotel booking system (PDF) (2026.12)](https://www.his.co.jp/assets/n_co_20261223.pdf))
- The intrusion method and vulnerability type are undisclosed. [Official] ([H.I.S., notice on unauthorized access to the European hotel booking system (PDF) (2026.12)](https://www.his.co.jp/assets/n_co_20261223.pdf))
- Where we looked: H.I.S. notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Keep the booking system disconnected from internal networks until the findings are in, and replace all integration accounts and keys.
- **Purge old bookings:** Set a retention limit and remove records of finished trips from the booking servers.
- **Vendor backups:** Require isolated backups and restore tests in the contract for vendor-run servers.

## References

- H.I.S., notice on unauthorized access to the European hotel booking system (PDF) (2026.12.23): https://www.his.co.jp/assets/n_co_20261223.pdf

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
