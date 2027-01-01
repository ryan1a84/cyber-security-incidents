# [Incident Record] Seoul Facilities Corporation (서울시설공단) (Public bike Ddareungi (따릉이))

> Summary: About 4.62 million members' IDs, phone numbers, dates of birth, etc. Member data harvested without authorization by exploiting a server web vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0130-SEOUL-BIKE-DDAREUNGI |
| Target | Seoul Facilities Corporation (Public bike Ddareungi) |
| Category | Domestic |
| Occurred | 2024.6.28 |
| Disclosed | 1.30 |
| Type | Web vulnerability |
| Damage | About 4.62 million members' IDs, phone numbers, dates of birth, etc. |
| Cause | Member data harvested without authorization by exploiting a server web vulnerability |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 2024.6.28: Over two days, 6.28–29, the attacker exploited a Ddareungi server vulnerability to harvest member data without authorization. Around the same time (6.28–30), the app server was also hit by a DDoS attack. [Reported]
- 2024.7: The vendor managing the KT Cloud servers submitted a report on a possible leak, but the Corporation did not report it to the Seoul Metropolitan Government or regulators (Seoul's own investigation). [Reported]
- 1.27: The Seoul Metropolitan Police Agency's cyber investigation unit found Ddareungi member data on the PC of a suspect in an unrelated case and notified the Corporation. [Reported]
- 1.30: The Corporation and Seoul disclosed signs of the leak, set up an emergency response headquarters, and reported to the PIPC and KISA. The scale identified at that time was about 4.5 million records (IDs and mobile phone numbers). [Official]
- 7.21: The affected scope was confirmed at about 4.62 million people, and individual notifications and compensation of a 30-day pass began. The items differ by member and included weight, address and guardian information; the Corporation said no third-party distribution or secondary damage had been confirmed. [Official]

## 2. Attack Techniques

- On June 28–29, 2024, the attacker exploited a security vulnerability in the Ddareungi server to harvest member data without authorization. The vulnerability type was not disclosed. [Reported] ([Boannews (보안뉴스), IDs and contact details leaked through unauthorized harvesting exploiting a server vulnerability in June 2024 (2026.7)](http://www.boannews.com/news/articleView.html?idxno=144773))
- The Corporation said it identified the cause as a web vulnerability, patched it, and strengthened monitoring for abnormal access. [Official] ([Kyunghyang Shinmun (경향신문), Article on Ddareungi leak confirmed at 4.62 million and compensation (2026.7.21)](https://www.khan.co.kr/article/202607212106015))
- There was a DDoS attack on the app server on June 28–30, 2024, and in July the KT Cloud server management vendor reported a possible leak, but the Corporation did not report or notify for about 1 year and 7 months. [Reported] ([The Fact (더팩트), Facilities Corporation silent for 1 year 7 months on Ddareungi hack… Seoul requests police investigation (2026.2.6)](https://news.tf.co.kr/read/life/2290348.htm))
- It came to light not through the Corporation's own monitoring but when police found member data on the PC of a suspect in another cybercrime and notified it on 1.27. [Reported] ([Newsis (뉴시스), After signs of 'Ddareungi' leak… government begins review of public institutions' staffing and budgets (2026.2.5)](https://www.newsis.com/view/NISX20260204_0003502918))

## 3. Prevention Checkpoints

- **App/web servers:** Check app and web APIs that return member data through regular vulnerability assessments and penetration tests, and patch immediately when issues are found.
- **Detection/reporting:** Catch bulk member-data lookups in a short time with real-time alerts, and move signs of compromise such as vendor reports straight into the reporting and notification process.
- **Reducing damage:** Collect less of items not essential to a rental service, such as weight and guardian information, and store old member data separately or destroy it.

## References

- YTN, Seoul public bike 'Ddareungi'… signs of member data leak (2026.1.30): https://www.ytn.co.kr/_ln/0115_202601301908041011
- Newsis, After signs of 'Ddareungi' leak… government begins review of public institutions' staffing and budgets (2026.2.5): https://www.newsis.com/view/NISX20260204_0003502918
- The Fact, Facilities Corporation silent for 1 year 7 months on Ddareungi hack… Seoul requests police investigation (2026.2.6): https://news.tf.co.kr/read/life/2290348.htm
- Boannews, IDs and contact details leaked through unauthorized harvesting exploiting a server vulnerability in June 2024 (2026.7): http://www.boannews.com/news/articleView.html?idxno=144773
- Kyunghyang Shinmun, Article on Ddareungi leak confirmed at 4.62 million and compensation (2026.7.21): https://www.khan.co.kr/article/202607212106015

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
