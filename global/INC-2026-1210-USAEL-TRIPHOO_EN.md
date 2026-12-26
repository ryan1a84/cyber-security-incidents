# [Incident Record] USAEL (travel agency booking system TRIPHOO, Japan)

> Summary: About 1.7M bookings and 650K customer registrations incl. passport numbers possibly leaked. Exploitation of a TRIPHOO software vulnerability, type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-USAEL-TRIPHOO |
| Target | USAEL (travel agency booking system TRIPHOO, Japan) |
| Category | Overseas |
| Occurred | 12.2 |
| Disclosed | 12.10 |
| Type | Supply chain |
| Damage | About 1.7M bookings and 650K customer registrations incl. passport numbers possibly leaked |
| Cause | Exploitation of a TRIPHOO software vulnerability, type undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The first suspicious activity was on 12.2 and it was detected about 23:00 on 12.6. The flaw was fixed on 12.7, booking was paused, then resumed on 12.11. [Official]
- A preliminary report went to Japan's privacy regulator on 12.10. The full scale was published on 12.25. [Official]
- Registration data was encrypted, but decryption cannot be ruled out. Passwords for external services stored by agencies are also in scope. [Official]
- Knock-on damage: ANA X about 24,800 people, Nippon Travel Corporate Solutions about 20,000, IACE Travel 1,717 and others. [Reported]

## 2. Attack Techniques

- A third party entered the server through a TRIPHOO software vulnerability. The type is undisclosed. [Official] ([USAEL, notice on TRIPHOO unauthorized access (2026.12.25)](https://www.usael.co.jp/news/incident-202612/))
- Where we looked: USAEL notice, TRAICY, SmartScope.

## 3. Prevention Checkpoints

- **Travel agencies:** Change every ticketing and payment service password stored in TRIPHOO.
- **Passport numbers:** Delete them after departure and store masked values irreversibly.

## References

- USAEL, notice on TRIPHOO unauthorized access (2026.12.25): https://www.usael.co.jp/news/incident-202612/
- TRAICY, USAEL、旅行会社向けシステム「TRIPHOO」に不正アクセス (2026.12.26): https://www.traicy.com/posts/20261226402020/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
