# [Incident Record] Booking.com (Netherlands)

> Summary: Unauthorized viewing of reservation information; reservation PINs reset in bulk. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0412-BOOKING-COM |
| Target | Booking.com (Netherlands) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.12 |
| Type | Data leak |
| Damage | Unauthorized viewing of reservation information (names, contact details, conversations with properties) |
| Cause | Unauthorized system access; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Booking.com informed customers by email over the April 11–12 weekend that a third party had accessed some guests' reservation information, and reset reservation PINs in bulk [Official]. It did not disclose the scale of damage.

## 2. Attack Techniques

- It emailed customers that it had found 'suspicious activity' and that a third party had accessed some guests' reservation information. [Official] ([BleepingComputer, New Booking.com data breach forces reservation PIN resets (2026.4.13)](https://www.bleepingcomputer.com/news/security/new-bookingcom-data-breach-forces-reservation-pin-resets/))
- This included names, emails, addresses, phone numbers and messages exchanged with properties. [Official] ([BleepingComputer, New Booking.com data breach forces reservation PIN resets (2026.4.13)](https://www.bleepingcomputer.com/news/security/new-bookingcom-data-breach-forces-reservation-pin-resets/))
- PINs for existing and past reservations were forcibly changed, and the number of people affected was not disclosed. [Official] ([BleepingComputer, New Booking.com data breach forces reservation PIN resets (2026.4.13)](https://www.bleepingcomputer.com/news/security/new-bookingcom-data-breach-forces-reservation-pin-resets/))
- The same weekend there were reports of scam contacts referencing reservation information, but a link was not confirmed. [Reported] ([BleepingComputer, New Booking.com data breach forces reservation PIN resets (2026.4.13)](https://www.bleepingcomputer.com/news/security/new-bookingcom-data-breach-forces-reservation-pin-resets/))
- The intrusion method and vulnerability type are undisclosed
- Where we looked: BleepingComputer, Check Point weekly report

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing access paths and account protection for property partner admin accounts (extranet).
- **Follow-on phishing:** If reservation information leaks, change the reservation verification method immediately and warn customers about impersonation contacts.

## References

- BleepingComputer, New Booking.com data breach forces reservation PIN resets (2026.4.13): https://www.bleepingcomputer.com/news/security/new-bookingcom-data-breach-forces-reservation-pin-resets/
- Check Point Research, 20th April – Threat Intelligence Report (2026.4.20): https://research.checkpoint.com/2026/20th-april-threat-intelligence-report/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
