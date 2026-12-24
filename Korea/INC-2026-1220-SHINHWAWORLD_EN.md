# [Incident Record] Landing Jeju Development (람정제주개발) (Jeju Shinhwa World booking system)

> Summary: Possible leak of name, gender, email, phone, membership number and bookings of some guests. Unauthorized outside access to the booking system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1220-SHINHWAWORLD |
| Target | Landing Jeju Development (람정제주개발) (Jeju Shinhwa World booking system) |
| Category | Domestic |
| Occurred | 12.12–12.13 |
| Disclosed | 12.20 |
| Type | Unauthorized access |
| Damage | Possible leak of name, gender, email, phone, membership number and bookings of some guests |
| Cause | Unauthorized outside access to the booking system; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.12–12.13: Unauthorized access to the booking system is estimated for these days. It was noticed on the 13th and reported. [Reported]
- 12.20: The notice was reported. The company said its website has no prepayment and warned of payment requests. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([GlobalE (글로벌E) report (2026.12.20)](https://www.globale.co.kr/news/articleView.html?idxno=42370))
- Where we looked: GlobalE (글로벌E) report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check MFA and IP limits on booking system admin accounts.
- **Booking data:** Booking details help payment scams, so separate them after the stay ends.

## References

- GlobalE (글로벌E) report (2026.12.20): https://www.globale.co.kr/news/articleView.html?idxno=42370

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
