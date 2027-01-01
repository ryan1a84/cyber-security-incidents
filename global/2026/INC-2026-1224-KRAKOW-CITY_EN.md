# [Incident Record] City of Kraków (mKraków app and city systems, Poland)

> Summary: City card and season tickets down in the app, leak being checked. Cybersecurity incident, cause undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-KRAKOW-CITY |
| Target | City of Kraków (mKraków app and city systems, Poland) |
| Category | Overseas |
| Occurred | 12.24 detected |
| Disclosed | 12.24 |
| Type | Service outage |
| Damage | City card and season tickets down in the app, leak being checked |
| Cause | Cybersecurity incident, cause undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Kraków detected an incident on Dec 24. City card, season ticket and timetable functions of the mKraków app and the open data portal went down. [Reported]
- Even valid season tickets could not be shown. The city is checking for a data leak and has notified CSIRT NASK. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Rzeczpospolita, Incydent cyberbezpieczeństwa w Krakowie, nie działają miejskie usługi (2026.12)](https://www.rp.pl/spoleczenstwo/art45682141-incydent-cyberbezpieczenstwa-w-krakowie-nie-dzialaja-miejskie-uslugi))
- Where we looked: Rzeczpospolita.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, cut internet-facing admin pages and remote access, and rehearse network isolation.
- **Fallback channel:** Decide in advance on temporary channels and deadline extensions for when online services go down.
- **Offline ticket checks:** Keep a card or paper way to prove a valid ticket when the app is down.

## References

- Rzeczpospolita, Incydent cyberbezpieczeństwa w Krakowie, nie działają miejskie usługi (2026.12.24): https://www.rp.pl/spoleczenstwo/art45682141-incydent-cyberbezpieczenstwa-w-krakowie-nie-dzialaja-miejskie-uslugi

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
