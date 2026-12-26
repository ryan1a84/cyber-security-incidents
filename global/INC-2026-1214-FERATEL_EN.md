# [Incident Record] feratel (tourism booking system Deskline, Austria)

> Summary: Destination and lodging bookings, then fake WhatsApp payment requests. Microsoft IIS flaw exploited, malware planted on servers.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-FERATEL |
| Target | feratel (tourism booking system Deskline, Austria) |
| Category | Overseas |
| Occurred | 12.14 detected |
| Disclosed | 12.14 |
| Type | Supply chain |
| Damage | Destination and lodging bookings, then fake WhatsApp payment requests |
| Cause | Microsoft IIS flaw exploited, malware planted on servers |
| Impact Scale | Large |
| Attack Cost | High (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- feratel, whose booking system serves tourist boards and lodgings in the Alps, confirmed a breach on Dec 14 and isolated systems. [Official]
- Booking data stored in Deskline are presumed compromised. It does not store card or bank data. [Official]
- From Dec 13 guests received fake WhatsApp messages about their real bookings. [Official]

## 2. Attack Techniques

- The Microsoft IIS flaw published on Dec 8 was used. feratel patched the same day but says it was exploited before defenses existed. [Official] ([feratel, information on the security incident (notice) (2026.12)](https://www.feratel.at/sicherheitsvorfall/))
- Malware was found on servers, the monitoring tool missed the intrusion at first, and logs may have been deleted. [Official] ([feratel, information on the security incident (notice) (2026.12)](https://www.feratel.at/sicherheitsvorfall/))
- Where we looked: feratel notice.

## 3. Prevention Checkpoints

- **Hunt after patching:** Even after an emergency patch, check web logs and new files from the period before it for web shells.
- **Ship logs off-host:** Send server logs to a separate store at once so they survive deletion by an intruder.
- **Follow-up scams:** Leaked booking or order details feed impersonation, so tell customers first that you never ask for payment outside the official app.

## References

- feratel, information on the security incident (notice) (2026.12.18): https://www.feratel.at/sicherheitsvorfall/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
