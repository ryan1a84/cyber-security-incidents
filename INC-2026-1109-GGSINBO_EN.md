# [Incident Record] Gyeonggi Credit Guarantee Foundation (website consultation booking system)

> Summary: Personal credit information of 2 people exposed. Attempt to harvest data through bulk external queries to the consultation booking system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-GGSINBO |
| Target | Gyeonggi Credit Guarantee Foundation (경기신용보증재단) (website consultation booking system) |
| Category | Domestic |
| Occurred | 6.29 |
| Disclosed | 11.9 |
| Type | Bulk web queries |
| Damage | Personal credit information of 2 people exposed |
| Cause | Attempt to harvest data through bulk external queries to the consultation booking system |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 6.29: Bulk external queries hit the foundation's website consultation booking system, later confirmed to be a hacking attempt to extract customer personal data. [Reported]
- 11.9: Gyeonggi Provincial Council member Choi Hye-kyung (최혜경) said during an administrative audit that personal credit information of 2 people was exposed. The foundation acknowledged that there had been a hacking attempt, that it reported to the Personal Information Protection Commission (PIPC) and KISA, and that it notified the 2 people of possible exposure. [Reported]

## 2. Attack Techniques

- It was a hacking attempt that sent bulk queries from outside to the consultation booking system to extract customer personal data. [Reported] ([Gukje News (국제뉴스), Gyeonggi Provincial Council's Choi Hye-kyung: "Hacking attempt on Gyeonggi Credit Guarantee consultation system... personal credit information of 2 people exposed" (2026.11.9)](https://www.gukjenews.com/news/articleView.html?idxno=3746769))

## 3. Prevention Checkpoints

- **Booking lookups:** Restrict booking lookups to the user's own bookings after identity verification, and check that lookup keys are not sequential or guessable. (based on inferred path)
- **Block bulk queries:** Apply rate limits and automatic blocking to repeated queries from the same IP/session, with real-time alerts, so it is caught the same day rather than after the fact.

## References

- Gukje News, Gyeonggi Provincial Council's Choi Hye-kyung: "Hacking attempt on Gyeonggi Credit Guarantee consultation system... personal credit information of 2 people exposed" (2026.11.9): https://www.gukjenews.com/news/articleView.html?idxno=3746769

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
