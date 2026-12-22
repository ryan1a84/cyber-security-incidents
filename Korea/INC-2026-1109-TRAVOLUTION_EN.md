# [Incident Record] Travolution (트래볼루션) (Bank of Trip / Seoul Pass booking management system)

> Summary: Names, nationalities and order information of bookers from 2022–2026; scale undisclosed. Intrusion into the booking management system and unauthorized query of the booking DB (path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-TRAVOLUTION |
| Target | Travolution (Bank of Trip / Seoul Pass booking management system) |
| Category | Domestic |
| Occurred | 11.6 |
| Disclosed | 11.9 |
| Type | Unauthorized DB query |
| Damage | Names, nationalities and order information of bookers from 2022–2026; scale undisclosed |
| Cause | Intrusion into the booking management system and unauthorized query of the booking DB (path undisclosed) |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.6: The booking management system came under external attack and the booking database was queried without authorization. [Reported]
- 11.8: The same system was attacked a second time. [Reported]
- 11.9: CEO Bae In-ho apologized and said the company had reported to the relevant authorities. He explained that names, nationalities, order numbers, product names, usage dates and party sizes of 2022–2026 bookings, and in some cases emails, phone numbers and on-site voucher identification codes, were included, while cards, accounts and passwords were excluded. The total scale was not disclosed. [Official/Reported]

## 2. Attack Techniques

- The attacker accessed the booking management system's database without authorization, but the intrusion method has not been disclosed. [Reported] ([NBN TV (내외경제TV), Travolution breached twice in two days··· four years of travel data leaked (2026.11.9)](https://www.nbntv.co.kr/news/articleView.html?idxno=4027211))
- The company said it blocked the intrusion path, replaced servers and major security keys, and invalidated previously issued privileges. [Official] ([NBN TV, Travolution breached twice in two days··· four years of travel data leaked (2026.11.9)](https://www.nbntv.co.kr/news/articleView.html?idxno=4027211))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: NBN TV; web search (Travolution, Seoul Pass, Bank of Trip)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Since it was breached again two days after the first attack, revoke and reissue all keys, tokens and admin accounts related to the booking system at once during the first response, and check for remaining access paths.
- **Cause undisclosed:** Set bulk-query alerts on the multi-year booking DB, and set retention periods to delete contact details and voucher codes of completed bookings.

## References

- NBN TV, Travolution breached twice in two days··· four years of travel data leaked (2026.11.9): https://www.nbntv.co.kr/news/articleView.html?idxno=4027211

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
