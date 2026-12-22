# [Incident Record] Ministry of Foreign Affairs (외교부) (DDoS)

> Summary: Ministry of Foreign Affairs website temporarily inaccessible, no data leaked. DDoS campaign by pro-Russian hacktivist group NoName057(16).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0417-MOFA-DDOS |
| Target | Ministry of Foreign Affairs (DDoS) |
| Category | Domestic |
| Occurred | 4.17 |
| Disclosed | 4.17 |
| Type | DDoS |
| Damage | Ministry of Foreign Affairs website temporarily inaccessible, no data leaked |
| Cause | DDoS campaign by pro-Russian hacktivist group NoName057(16) |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Availability |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- DDoS campaign by pro-Russian hacktivist group NoName057(16)
- Around 5 p.m. on 4.17, the Ministry of Foreign Affairs website was slowed and disrupted by DDoS [Official]
- Blocked and restored in cooperation with the National Information Resources Service (국정자원), with intensive security monitoring activated [Official]
- NoName057(16) claimed attacks from 4.13 and also posted a screenshot of the Democratic Party site outage [Reported]
- Not confirmed: The same group also claimed an outage of the Democratic Party of Korea (더불어민주당) site, but only the attacker's posted screenshot exists, so it was left out of the table.

## 2. Attack Techniques

- The attack tool is DDoSia, a self-built crowdsourced botnet. [Reported] ([Newsis (뉴시스), Russian hackers claim DDoS attacks on Korea's Ministry of Foreign Affairs and others (2026.4.20)](https://nwww.newsis.com/view/NISX20260420_0003598107))
- Volunteers join by installing the program and are rewarded in cryptocurrency; there are more than 4,000. [Reported] ([Newsis, Russian hackers claim DDoS attacks on Korea's Ministry of Foreign Affairs and others (2026.4.20)](https://nwww.newsis.com/view/NISX20260420_0003598107))
- On April 13, the group launched the '#OpSouthKorea' campaign on Telegram. [Claimed] ([Newsis, Russian hackers claim DDoS attacks on Korea's Ministry of Foreign Affairs and others (2026.4.20)](https://nwww.newsis.com/view/NISX20260420_0003598107))
- The trigger was reported to be Korea's February 20 announcement that it was considering joining NATO's PURL. [Reported] ([Newsis, Russian hackers claim DDoS attacks on Korea's Ministry of Foreign Affairs and others (2026.4.20)](https://nwww.newsis.com/view/NISX20260420_0003598107))
- DDoSia receives targets and settings from C2 and uses HTTP/2 abuse and cache busting. [Reported] ([Boannews (보안뉴스), NoName057(16)'s volunteer-driven DDoS tool (2026.1.9)](http://www.boannews.com/news/articleView.html?idxno=141407))
- In its April claims, the group listed up to 22 organizations as simultaneous targets at once. [Claimed] ([AhnLab ASEC, Dark Web Threat Actor Trend Report April 2026 (2026.5.11)](https://asec.ahnlab.com/en/93634/))

## 3. Prevention Checkpoints

- **Cache busting:** Filter requests that bypass the cache with random queries at the front end.
- **Connection limits:** Cap the number of streams and requests per HTTP/2 connection.
- **Attack warnings:** Watch target announcements on hacktivist Telegram channels and raise defense levels in advance.

## References

- Money Today (머니투데이), Ministry of Foreign Affairs hit by DDoS attack, website down for a time (2026.4.17): https://www.mt.co.kr/politics/2026/04/17/2026041722111729219
- YTN, Ministry of Foreign Affairs website down for a time… DDoS attack occurs (2026.4.18): https://www.ytn.co.kr/_ln/0101_202604180016162731
- Newsis, Russian hackers claim DDoS attacks on Korea's Ministry of Foreign Affairs and other government agencies (2026.4.20): https://nwww.newsis.com/view/NISX20260420_0003598107
- Boannews, NoName057(16)'s volunteer-driven DDoS tool (2026.1.9): http://www.boannews.com/news/articleView.html?idxno=141407
- AhnLab ASEC, Dark Web Threat Actor Trend Report April 2026 (2026.5.11): https://asec.ahnlab.com/en/93634/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
