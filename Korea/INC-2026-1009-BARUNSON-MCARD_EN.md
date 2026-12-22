# [Incident Record] Barun Company (바른컴퍼니) (Barunson M Card and other mobile wedding invitations)

> Summary: Possible leak of 2016–2021 mobile wedding invitation and first-birthday party invitation data. An external attacker illegally accessed the DB and altered invitation titles; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1009-BARUNSON-MCARD |
| Target | Barun Company (Barunson M Card and other mobile wedding invitations) |
| Category | Domestic |
| Occurred | 2025.11 |
| Disclosed | 10.9 |
| Type | Unauthorized DB access and tampering |
| Damage | Possible leak of 2016–2021 mobile wedding invitation and first-birthday party invitation data |
| Cause | An external attacker illegally accessed the DB and altered invitation titles; intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 2025.11: In November–December 2025 an external attacker illegally accessed the company DB and altered the titles of mobile wedding invitations. [Reported]
- 10.7: Barun Company confirmed the intrusion about 10 months later. [Reported]
- 10.9: Customers who used mobile wedding invitations made on Barunson Card, Barunson Mall, Premier Paper, The Card and Bhands Card in 2016–2021 were notified of a possible personal information leak. The data involved includes names and contact numbers of the groom, bride and parents, bank accounts for wedding gifts, babies' names and birthdays for first-birthday parties, and guestbook writers' names, passwords and IPs; the company said actual exfiltration had not been confirmed. [Reported]
- 10.10: It was reported that the company reported to KISA and the PIPC and took measures such as deleting the inserted strings, checking for vulnerabilities and invalidating invitation authentication codes. The scale of damage was not disclosed. [Reported]

## 2. Attack Techniques

- An external attacker illegally accessed the company database and altered invitation titles by inserting strings; the company confirmed the intrusion about 10 months later. [Reported] ([Electronic Times (전자신문), Barunson M Card hack belatedly confirmed… gift bank accounts and baby data possibly leaked (2026.10.10)](https://www.etnews.com/20261010000016))
- As follow-up measures the company cited stronger account security and invalidation of the authentication codes used to edit invitations, but did not disclose how the DB was accessed. [Reported] ([Electronic Times, Barunson M Card hack belatedly confirmed… gift bank accounts and baby data possibly leaked (2026.10.10)](https://www.etnews.com/20261010000016))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Electronic Times, Digital Daily, ZDNet, Dailysecu and Boannews reports; search of the Barunson Card website notices (original not confirmed)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Separate and destroy mobile invitation data (2016–2021) whose service or retention period has ended from the production DB, and put integrity monitoring on DB-modifying queries so that tampering is not discovered months late.
- **Cause undisclosed:** Apply encryption and minimal-retention principles even to data used on public pages, such as guestbook passwords and gift bank accounts.

## References

- Electronic Times, Barunson M Card hack belatedly confirmed… gift bank accounts and baby data possibly leaked (2026.10.10): https://www.etnews.com/20261010000016
- Dailysecu (데일리시큐), Mass leak of mobile wedding invitation personal data… Barun Company hit by another security incident within two months (2026.12.3): https://www.dailysecu.com/news/articleView.html?idxno=209937

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
