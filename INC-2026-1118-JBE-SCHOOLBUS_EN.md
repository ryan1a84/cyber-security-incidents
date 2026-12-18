# [Incident Record] Jeonbuk State Office of Education (전북특별자치도교육청) (school vehicle management system)

> Summary: Students' names and addresses, parents' contact numbers, school bus routes; scale undisclosed. Intrusion path undisclosed (noticed through notification from the Ministry of Education's Cyber Safety Center).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1118-JBE-SCHOOLBUS |
| Target | Jeonbuk State Office of Education (school vehicle management system) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.18 |
| Type | System breach and data leak |
| Damage | Students' names and addresses, parents' contact numbers, school bus routes; scale undisclosed |
| Cause | Intrusion path undisclosed (noticed through notification from the Ministry of Education's Cyber Safety Center) |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.15: Hacking forum account 'KimJEN' posted 'sharing the entire jbe.go.kr database', claiming to have obtained school bus vehicle numbers and routes, parents' names and phone numbers, and students' names. [Claimed]
- 11.15: At 6:46 p.m., the Ministry of Education's Cyber Safety Center (교육부 사이버안전센터) notified the office of education of signs of a suspected personal data leak. [Reported]
- 11.18: It was reported that the office of education announced the leak of 8 items from the school vehicle management system: school name, student name, grade, class, home address, guardian contact number, school bus vehicle number and route. The number of victims and the initial intrusion time were not confirmed. [Official/Reported]
- 11.18: The confirmed items largely overlap with the hacker's claim, but whether the posted data came from this incident was not confirmed. [Reported]

## 2. Attack Techniques

- The office of education learned of the incident through the Ministry of Education's Cyber Safety Center notification, and stated it was investigating the leak path and cause, access rights management and system vulnerabilities. [Reported] ([Dailysecu (데일리시큐), Jeonbuk Office of Education school vehicle management system hacked… student and parent personal data leak confirmed (2026.11.18)](https://www.dailysecu.com/news/articleView.html?idxno=209579))
- Forum account KimJEN claimed to have obtained the jbe.go.kr database, and a linked Telegram channel also announced plans to release information on CSAT (수능) test takers, but presented no evidence. [Claimed] ([Dailysecu, [Exclusive] Hacker claims leak of Jeonbuk Office of Education hacked data… Telegram post says "will release CSAT test taker information" (2026.11.15)](https://www.dailysecu.com/news/articleView.html?idxno=209538))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu (2 articles); web search (KimJEN Jeonbuk Office of Education)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check the externally exposed pages and access rights of the school vehicle management system, and minimize query permissions for information from which movements can be inferred, such as student addresses and routes.
- **Dark web monitoring:** Continuously monitor forum and Telegram posts mentioning the institution's domain so it is noticed internally before outside notification.

## References

- Dailysecu, Jeonbuk Office of Education school vehicle management system hacked… student and parent personal data leak confirmed (2026.11.18): https://www.dailysecu.com/news/articleView.html?idxno=209579
- Dailysecu, [Exclusive] Hacker claims leak of Jeonbuk Office of Education hacked data… Telegram post says "will release CSAT test taker information" (2026.11.15): https://www.dailysecu.com/news/articleView.html?idxno=209538

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
