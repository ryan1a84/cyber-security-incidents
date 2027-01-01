# [Incident Record] Nestlé Korea (네슬레코리아) (headquarters systems)

> Summary: Possible leak of name, date of birth, contacts, address and job application data. Outside attack on HQ systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1212-NESTLE-KOREA |
| Target | Nestlé Korea (네슬레코리아) (headquarters systems) |
| Category | Domestic |
| Occurred | 11.19–11.28 |
| Disclosed | 12.12 |
| Type | Outside cyberattack |
| Damage | Possible leak of name, date of birth, contacts, address, job application data; scale undisclosed |
| Cause | Unauthorized system access by outside cyberattack; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-23 |

## 1. Incident Overview

- Around 11.19 to 11.28: There was unauthorized outside access. The leak was confirmed around 12.9. [Reported]
- 12.12: Nestlé Korea posted an apology on its website. Name, date of birth, contacts, address and job application data were affected; the Korean count was not disclosed. [Reported]
- As of 12.11 only the Swiss HQ statement existed, so it was left out of scope; it was moved into the records after the Korean notice was confirmed.

## 2. Attack Techniques

- The intrusion method and the type of system breached are undisclosed. The company only said 'outside cyberattack'. [Reported] ([Dailysecu, 네슬레코리아, 사이버 공격으로 개인정보 유출…입사지원 정보도 포함 (2026.12.22)](https://www.dailysecu.com/news/articleView.html?idxno=210427))
- Where we looked: Dailysecu report, the earlier HQ note (analysis/not-in-table-2026-12-16.md).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Delete job application data on schedule once hiring ends.
- **Korean entity:** For HQ system incidents, get confirmation of Korean data subjects at once to bring the notice forward.

## References

- Dailysecu, 네슬레코리아, 사이버 공격으로 개인정보 유출…입사지원 정보도 포함 (2026.12.22): https://www.dailysecu.com/news/articleView.html?idxno=210427

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
