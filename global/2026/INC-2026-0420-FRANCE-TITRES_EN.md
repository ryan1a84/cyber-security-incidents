# [Incident Record] France Titres (ANTS, France)

> Summary: Data of 11.7 million accounts on the ID card and driver's license issuing agency's portal leaked. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0420-FRANCE-TITRES |
| Target | France Titres (ANTS, France) |
| Category | Overseas |
| Occurred | 4.15 |
| Disclosed | 4.20 |
| Type | Data leak |
| Damage | Data of 11.7 million ants.gouv.fr accounts leaked |
| Cause | Portal account data leak; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- France Titres (ANTS), the French government agency responsible for issuing ID cards, passports and vehicle registrations, confirmed a leak of portal account data [Official]. After a hacker claimed to be selling 19 million records, the agency confirmed 11.7 million affected accounts [Official/Claimed].

## 2. Attack Techniques

- On April 15, the agency detected a security incident that could expose data of ants.gouv.fr account holders. [Official] ([BleepingComputer, French govt agency confirms breach as hacker offers to sell data (2026.4.21)](https://www.bleepingcomputer.com/news/security/french-govt-agency-confirms-breach-as-hacker-offers-to-sell-data/))
- It includes login IDs, names, emails, dates of birth and unique account numbers, and for some, addresses, places of birth and phone numbers. [Official] ([BleepingComputer, French govt agency confirms breach as hacker offers to sell data (2026.4.21)](https://www.bleepingcomputer.com/news/security/french-govt-agency-confirms-breach-as-hacker-offers-to-sell-data/))
- On April 16, 'breach3d' posted on a hacking forum offering to sell up to 19 million records. [Claimed] ([BleepingComputer, French govt agency confirms breach as hacker offers to sell data (2026.4.21)](https://www.bleepingcomputer.com/news/security/french-govt-agency-confirms-breach-as-hacker-offers-to-sell-data/))
- The agency later confirmed 11.7 million accounts were affected and reported to CNIL and the Paris prosecutor's office, and ANSSI joined the investigation. [Official] ([BleepingComputer, French govt agency confirms breach as hacker offers to sell data (2026.4.21)](https://www.bleepingcomputer.com/news/security/french-govt-agency-confirms-breach-as-hacker-offers-to-sell-data/))
- The intrusion method and vulnerability type are undisclosed
- Where we looked: BleepingComputer, Check Point weekly report

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the citizen portal's account lookup API and admin access paths.
- **Secondary damage:** Warn in advance about texts and calls impersonating the agency using the leaked data.

## References

- BleepingComputer, French govt agency confirms breach as hacker offers to sell data (2026.4.21): https://www.bleepingcomputer.com/news/security/french-govt-agency-confirms-breach-as-hacker-offers-to-sell-data/
- Check Point Research, 27th April – Threat Intelligence Report (2026.4.27): https://research.checkpoint.com/2026/27th-april-threat-intelligence-report/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
