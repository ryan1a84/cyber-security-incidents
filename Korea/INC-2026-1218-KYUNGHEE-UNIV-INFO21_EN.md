# [Incident Record] Kyung Hee University (경희대학교) (portal and Info21)

> Summary: 17 data items incl. resident and alien registration numbers; headcount under investigation. About 7 hours of abnormal access to the portal and Info21; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-KYUNGHEE-UNIV-INFO21 |
| Target | Kyung Hee University (portal and Info21) |
| Category | Domestic |
| Occurred | 12.11 |
| Disclosed | 12.18 |
| Type | Unauthorized access (path undisclosed) |
| Damage | 17 data items incl. resident and alien registration numbers; headcount under investigation |
| Cause | About 7 hours of abnormal access to the portal and Info21; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.11: For about 7 hours, from around 5 p.m. to around 11:56 p.m., an outsider accessed the university website and the academic and administrative portal 'Info21' without going through normal procedures. [Reported]
- 12.15: Around 5 p.m., the university found signs of the leak. [Reported]
- 12.18: The university announced it in a website notice and individual emails. Those affected are current students, graduates, international students and staff; the 17 items include resident registration numbers, alien registration numbers, names, user IDs, encrypted passwords, mobile numbers, emails, DI and the last login IP. The number of people is under investigation. [Reported]
- 12.18: The university blocked the attack IPs, reported to the Ministry of Education and the PIPC, and is requesting a police investigation. The same university also had an Info21 attack in February that leaked 89 students' data ([INC-2026-0301-KYUNGHEE-UNIV](INC-2026-0301-KYUNGHEE-UNIV_EN.md)). [Reported]
- 12.22: The university said it believes the attack used advanced artificial intelligence (AI). The basis was not given. The student council is pursuing legal action; of 319 respondents to its damage survey, 222 said they would join a collective mediation. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The university only said access was made by abnormal means; the path is under investigation. [Reported] ([Jemin Ilbo (제민일보), Kyung Hee 'Info21' breached for 7 hours… 17 items incl. resident registration numbers leaked (2026.12.18)](https://www.jemin.com/news/articleView.html?idxno=852982))
- The university presumes the hack used advanced AI. Its basis and the actual method were not disclosed. [Reported] ([News1 (뉴스1), [Exclusive] Kyung Hee University, hit by data leak, says “advanced AI hack presumed”… student council pursues legal action (2026.12.22)](https://www.news1.kr/society/incident-accident/6394214))
- Where we looked: Jemin Ilbo, YTN and News1 reports, Dailysecu 12.18 list.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check the externally exposed points of the portal and website, and whether what was fixed after the February incident was breached again.
- **Detection:** Alert on bulk lookups and late-night access to the portal by account and IP. This time it took 4 days to notice.
- **Damage reduction:** Encrypt and store resident registration numbers separately, and show them on lookup screens only when truly needed.

## References

- Jemin Ilbo (제민일보), Kyung Hee 'Info21' breached for 7 hours… 17 items incl. resident registration numbers leaked (2026.12.18): https://www.jemin.com/news/articleView.html?idxno=852982
- YTN, Personal data leak at Kyung Hee University... students and graduates affected (2026.12.18): https://www.ytn.co.kr/_ln/0103_202612182115036903
- Dailysecu (데일리시큐), Kyung Hee portal and Info21 personal data leak… resident and alien registration numbers among leaked items (2026.12.18): https://www.dailysecu.com/news/articleView.html?idxno=210355
- News1 (뉴스1), [Exclusive] Kyung Hee University, hit by data leak, says “advanced AI hack presumed”… student council pursues legal action (2026.12.22): https://www.news1.kr/society/incident-accident/6394214

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
