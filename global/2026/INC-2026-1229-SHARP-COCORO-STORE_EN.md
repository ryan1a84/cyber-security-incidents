# [Incident Record] Sharp (official COCORO STORE online shop, Japan)

> Summary: About 198,000 customers' names, addresses, phones, emails and order amounts. Unauthorized access to the store system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-SHARP-COCORO-STORE |
| Target | Sharp (official COCORO STORE online shop, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.29 |
| Type | Data leak |
| Damage | About 198,000 customers' names, addresses, phones, emails and order amounts |
| Cause | Unauthorized access to the store system; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.29: The company announced the leak. The store stays closed until it is confirmed safe. [Reported]
- Campaign entrants and survey respondents are included. Card data and passwords are not. [Reported]
- This is separate from the 17,269 Sharp customers in the Sagawa breach (INC-2026-0930-SAGAWA-EXPRESS). [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Hokkaido Shimbun, 198,000 leaked from Sharp online store (2026.12.29)](https://www.hokkaido-np.co.jp/article/1435266/))
- Where we looked: Hokkaido Shimbun (Kyodo), leak tracker. The company notice could not be read.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Delete campaign and survey data from the store right after the event.

## References

- Hokkaido Shimbun, 198,000 leaked from Sharp online store (2026.12.29): https://www.hokkaido-np.co.jp/article/1435266/
- Leak tracker, Sharp COCORO STORE (2026.12.29): https://jouhourouei.clipmaster.jp/cases/6243d384c5d8cfa8

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
