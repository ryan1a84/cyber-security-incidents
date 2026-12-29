# [Incident Record] WILLERS (mobi on-demand transit; used by Rifu, Nishihara and others, Japan)

> Summary: 8 users’ names, emails and ticket data, incl. one in Rifu. Unauthorized access to the mobi system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-WILLERS-MOBI |
| Target | WILLERS (mobi on-demand transit; used by Rifu, Nishihara and others, Japan) |
| Category | Overseas |
| Occurred | 12.16 |
| Disclosed | 12.28 |
| Type | Supply chain |
| Damage | 8 users’ names, emails and ticket data, incl. one in Rifu |
| Cause | Unauthorized access to the mobi system; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.16 to 12.21: Unauthorized access continued. Monitoring caught it on the evening of 12.21. [Official]
- 12.23: A leak of 8 records was confirmed. Card data is held separately by a payment processor. [Official]
- Downstream: one record in Rifu, Miyagi. Nishihara, Okinawa, also posted a notice. [Official]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([WILLERS, Notice on unauthorized access to mobi (2026.12.28)](https://www.willer.co.jp/assets/img/page/top/mobi-news202612.pdf))
- Where we looked: WILLERS notice, Rifu notice. Only the title of the Nishihara notice was seen.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Local governments should confirm by contract who holds user data for outsourced apps.

## References

- WILLERS, Notice on unauthorized access to mobi (2026.12.28): https://www.willer.co.jp/assets/img/page/top/mobi-news202612.pdf
- Rifu Town, Notice on mobi system leak (2026.12.28): https://www.town.rifu.miyagi.jp/gyosei/soshikikarasagasu/seikatu/koukyoukoutu/1/8775.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
