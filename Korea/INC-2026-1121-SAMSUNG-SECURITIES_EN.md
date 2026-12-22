# [Incident Record] Samsung Securities (삼성증권)

> Summary: 13,895 people. Intrusion into the VOC system, attachment files leaked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1121-SAMSUNG-SECURITIES |
| Target | Samsung Securities |
| Category | Domestic |
| Occurred | 11.21 |
| Disclosed | 11.21 |
| Type | Web |
| Damage | 13,895 people |
| Cause | Intrusion into the VOC system, attachment files leaked |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- In report section 3.8 this is grouped under the 'Daishin Securities, Samsung Securities, Korea Exchange' entry. None of the three disclosed the vulnerability type.
- Samsung Securities: The attacker intruded into the Voice of Customer system and took attachment files (driver's license numbers, etc.) [Official].

## 2. Attack Techniques

- Immediately after confirming the intrusion, the company blocked the IP and suspended the VOC service. [Reported] ([Herald Economy (헤럴드경제), Hacking wave hits Samsung Securities (2026.11.23)](https://biz.heraldcorp.com/article/10945791))
- 8,241 people on November 21 → 3,927 a week later → 1,727 more confirmed on December 4. [Official] ([Business Watch (비즈니스워치), Samsung Securities confirms 1,727 more (2026.12.4)](https://news.bizwatch.co.kr/article/market/2026/12/04/0031))
- Financial authorities announced traces of the Chinese-made AI intrusion tool ARTEX on IPs used in the chain of hacks on the financial sector (not specifically tied to the Samsung Securities case) [Reported] ([Herald Economy, Cards stolen, securities breached… string of financial sector hacks overloads investigating police (2026.12.10)](https://biz.heraldcorp.com/article/10965351))
- Police are weighing the possibility that AI was used in the simultaneous financial sector hacks [Inferred] ([Herald Economy, Cards stolen, securities breached… string of financial sector hacks overloads investigating police (2026.12.10)](https://biz.heraldcorp.com/article/10965351))
- On December 8, the Seoul Metropolitan Police Agency began a preliminary investigation (pre-booking inquiry) into the Samsung Securities case [Reported] ([Digital Daily (디지털데일리), Personal data of 21,856 people leaked… police begin preliminary investigation into NH Investment and Samsung Securities hacks (2026.12.8)](https://www.ddaily.co.kr/page/view/2026120813370047253))
- The National Office of Investigation (국수본) said it would join the investigation if confirmed to be the same crime as the earlier AI hacks on the financial sector [Reported] ([Korea Economic Daily (한국경제), Even the Korea Securities Depository breached… chain of AI hacks in the securities industry too (2026.12.8)](https://www.hankyung.com/article/202612087076i))
- It was reported that the leaked items also included encrypted account passwords and HTS IDs [Reported] ([Korea Economic Daily, Even the Korea Securities Depository breached… chain of AI hacks in the securities industry too (2026.12.8)](https://www.hankyung.com/article/202612087076i))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Byline Network 11.23; Nocut News 11.23; Smart Today 11.23; Herald Economy English 11.23; Business Watch 12.4; Kuki News 12.4 (failed to open)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the attachment viewing permissions of the Voice of Customer (VOC) system. (based on inferred path)
- **Complaint attachments:** Delete attachments containing driver's license numbers and the like after processing.

## References

- Byline Network (바이라인네트워크), Samsung Securities VOC (2026.11.23): https://byline.network/2026/11/1123-2/
- Herald Economy, Hacking wave hits Samsung Securities (2026.11.23): https://biz.heraldcorp.com/article/10945791
- Business Watch, Samsung Securities confirms 1,727 more (2026.12.4): https://news.bizwatch.co.kr/article/market/2026/12/04/0031
- Herald Economy, Cards stolen, securities breached… string of financial sector hacks overloads investigating police (2026.12.10): https://biz.heraldcorp.com/article/10965351
- Digital Daily, Personal data of 21,856 people leaked… police begin preliminary investigation into NH Investment and Samsung Securities hacks (2026.12.8): https://www.ddaily.co.kr/page/view/2026120813370047253
- Korea Economic Daily, Even the Korea Securities Depository breached… chain of AI hacks in the securities industry too (2026.12.8): https://www.hankyung.com/article/202612087076i

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
