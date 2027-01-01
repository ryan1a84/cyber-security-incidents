# [Incident Record] Museum of Nature and Human Activities, Hyogo (seminar system, Japan)

> Summary: 26,624 entries of seminar applicants and staff: names, addresses, login passwords. Unauthorized DB access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-HYOGO-HITOHAKU |
| Target | Museum of Nature and Human Activities, Hyogo (seminar system, Japan) |
| Category | Overseas |
| Occurred | 12.13 |
| Disclosed | 12.29 |
| Type | Data leak |
| Damage | 26,624 entries of seminar applicants and staff: names, addresses, login passwords |
| Cause | Unauthorized DB access; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.13: The DB was accessed without permission. The museum began checking when seminar sign-ups failed on 12.24. [Reported]
- 12.28: The leak was confirmed and the website taken down. It was announced on 12.29. [Reported]
- Members cannot change passwords while the site is down. It reopens on 1.5. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([mediadogs, Hitohaku museum leaks data of 26,624 (2026.12.30)](https://mediadogs.jp/2026/12/30/hitohaku-museum-data-leak/))
- Where we looked: mediadogs. The Kobe Shimbun article did not open.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check DB read volume daily. Here it went unnoticed for 11 days.
- **Event sign-ups:** Delete sign-up data on a set date after events end.

## References

- mediadogs, Hitohaku museum leaks data of 26,624 (2026.12.30): https://mediadogs.jp/2026/12/30/hitohaku-museum-data-leak/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
