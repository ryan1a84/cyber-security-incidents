# [Incident Record] Maine Department of Labor (unemployment system ReEmployME, USA)

> Summary: Online unemployment claims down for over two weeks; payments delayed; leak status undisclosed. System shut after a surge of suspicious activity; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-MAINE-LABOR-UI |
| Target | Maine Department of Labor (unemployment system ReEmployME, USA) |
| Category | Overseas |
| Occurred | 12.14 |
| Disclosed | 12.16 |
| Type | Service outage |
| Damage | Online unemployment claims down for over two weeks; payments delayed; leak status undisclosed |
| Cause | System shut after a surge of suspicious activity; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.14: The system was shut after suspicious activity rose. Claims are taken by phone. [Reported]
- 12.24: Payments resumed by manual processing, reaching about 32% of those who filed by phone 12.14–12.23. [Reported]
- The state called it part of an effort against unemployment programs nationwide. Federal agencies are investigating. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Maine Public, unemployment system offline due to cyberattack (2026.12.16)](https://www.mainepublic.org/maine/2026-12-16/maines-unemployment-system-temporarily-offline-due-to-cyberattack))
- Where we looked: Maine Public, Bangor Daily News.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Alert on payment account changes combined with mass login attempts.
- **Payment continuity:** Prepare lists and approvals for paying without the system.

## References

- Maine Public, unemployment system offline due to cyberattack (2026.12.16): https://www.mainepublic.org/maine/2026-12-16/maines-unemployment-system-temporarily-offline-due-to-cyberattack
- Bangor Daily News, Maine restarts unemployment payments (2026.12.28): https://www.bangordailynews.com/2026/12/28/politics/state-politics/maine-restarts-unemployment-payments-after-cyberattack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
