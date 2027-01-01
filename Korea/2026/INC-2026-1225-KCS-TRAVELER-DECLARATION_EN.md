# [Incident Record] Korea Customs Service (관세청) (traveler customs declaration website)

> Summary: About 860,000 people (estimate): name, birth date, first 3 characters of passport number, some declaration details. Automated access suspected to use AI; flaw undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-KCS-TRAVELER-DECLARATION |
| Target | Korea Customs Service (관세청) (traveler customs declaration website) |
| Category | Domestic |
| Occurred | 12.22 |
| Disclosed | 12.25 |
| Type | Automated abnormal access |
| Damage | About 860,000 people (estimate): name, birth date, first 3 characters of passport number, some declaration details |
| Cause | Automated access suspected to use AI; flaw undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-26 |

## 1. Incident Overview

- About five years of user data since the 2021 launch is thought to be affected. [Reported]
- 12.22 about 17:00: Fast, automated abnormal access was found and blocked. [Reported]
- 12.24: An emergency meeting was held. The NIS and KISA were asked for a joint check. [Reported]
- 12.25: A press release was issued and people possibly affected were notified. [Reported]
- Items: name, birth date, first 3 characters of passport number (last 6 masked), some declaration details, number of family members, crew status. The personal customs code is not on the estimated list. [Reported]

## 2. Attack Techniques

- The agency said it suspects hacking that used AI. This is not confirmed. [Reported] ([Boannews, Customs traveler declaration website leaks about 860,000 people's data (2026.12.25)](https://www.boannews.com/news/articleView.html?idxno=148243))
- Fast, automated queries suggest the declaration website was attacked directly. [Inferred] ([NBN TV, Customs declaration site breach, 860,000 people estimated (2026.12.25)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029737))
- The intrusion method and flaw type are undisclosed. [Reported] ([News Spirit, Even the Customs Service was breached (2026.12.25)](https://www.newsspirit.kr/news/articleView.html?idxno=33747))
- Where we looked: Boannews, NBN TV, News Spirit, SBS. The apology notice on the declaration site did not load.

## 3. Prevention Checkpoints

- **Lookup API:** Check authorization so declarations never leave without verifying the person. (based on inferred path)
- **Automation detection:** Stop bursts of sequential lookups with rate limits and block rules. (based on inferred path)
- **Retention:** Separate or delete declarations from the public website once entry is complete.

## References

- NBN TV, Customs declaration site breach, 860,000 people estimated (2026.12.25): https://www.nbntv.co.kr/news/articleView.html?idxno=4029737
- Boannews, Customs traveler declaration website leaks about 860,000 people's data (2026.12.25): https://www.boannews.com/news/articleView.html?idxno=148243
- News Spirit, Even the Customs Service was breached (2026.12.25): https://www.newsspirit.kr/news/articleView.html?idxno=33747

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
